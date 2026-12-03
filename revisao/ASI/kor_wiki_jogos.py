"""Compara os jogos do banco (kor-1) com 'NNNN년 K리그의 경기 결과' da Wikipédia em coreano."""
import re, sys, os, sqlite3, urllib.parse, datetime, collections
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.join(os.getcwd(), "revisao", "ASI"))
import baixar
KO = [("할렐루야","Hallelujah FC"),("부산","Busan IPark"),("대우","Busan IPark"),("제주","Jeju United"),("유공","Jeju United"),("부천","Jeju United"),("FC 서울","FC Seoul"),("럭키","FC Seoul"),("LG","FC Seoul"),("안양","FC Seoul"),
("전북","Jeonbuk Hyundai Motors"),("포항","Pohang Steelers"),("포철","Pohang Steelers"),("울산","Ulsan Hyundai"),("현대 호랑이","Ulsan Hyundai"),("현대","Ulsan Hyundai"),("성남","Seongnam FC"),("일화","Seongnam FC"),("천안","Seongnam FC"),("수원 삼성","Suwon Samsung Bluewings"),("전남","Jeonnam Dragons"),("전북","Jeonbuk Hyundai Motors"),
("인천","Incheon United"),("경남","Gyeongnam FC"),("강원","Gangwon FC"),("대전","Daejeon Hana Citizen"),("김천","Gimcheon Sangmu"),("상주","Sangju Sangmu"),("대구","Daegu FC"),("광주 상무","Gwangju Sangmu"),("광주","Gwangju FC"),("수원 FC","Suwon FC"),
("국민은행","Kookmin Bank"),("한일은행","Hanil Bank"),("상무","Sangmu"),("버팔로","Chonbuk Buffalo")]
def ko(x):
    x = re.sub(r"\[\[([^|\]]*\|)?([^\]]*)\]\]", r"\1\2", x)
    for k, v in KO:
        if k in x: return v
    return None
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
for ano in sys.argv[1:]:
    arq = baixar.pegar("https://ko.wikipedia.org/w/index.php?title=" + urllib.parse.quote(f"{ano}년 K리그의 경기 결과") + "&action=raw")
    s = open(arq, encoding="utf-8").read()
    W = []
    for box in re.findall(r"\{\{축구 경기 정보2(.*?)\n\}\}", s, re.S):
        d = re.search(r"날짜\s*=\s*(?:\[\[)?(\d{4})년\s*(?:\]\])?\s*(?:\[\[)?(\d+)월\s*(\d+)일", box)
        t1 = re.search(r"팀1\s*=\s*([^\n]*)", box); t2 = re.search(r"팀2\s*=\s*([^\n]*)", box); sc = re.search(r"득점\s*=\s*(\d+)\s*[-:–]\s*(\d+)", box)
        if not (d and t1 and t2 and sc): continue
        W.append((f"{d.group(1)}-{int(d.group(2)):02d}-{int(d.group(3)):02d}", ko(t1.group(1)), ko(t2.group(1)), int(sc.group(1)), int(sc.group(2))))
    B = c.execute("""select p.data, cm.nome, cv.nome, p.gols_mandante, p.gols_visitante, p.resultado_especial from partida p join edicao e using(edicao_id) join competicao co using(competicao_id)
        join clube cm on cm.clube_id=p.mandante_id join clube cv on cv.clube_id=p.visitante_id where co.slug='kor-1' and e.temporada=?""", (ano,)).fetchall()
    idx = collections.defaultdict(list)
    for b in B: idx[(b[0], b[1], b[2])].append(b)
    ok = 0; dif = []
    for w in W:
        bs = idx.get((w[0], w[1], w[2]))
        if bs and (bs[0][3], bs[0][4]) == (w[3], w[4]): ok += 1
        else:
            # mesma data, par invertido ou outra data
            alt = [b for b in B if {b[1], b[2]} == {w[1], w[2]} and abs((datetime.date.fromisoformat(b[0]) - datetime.date.fromisoformat(w[0])).days) <= 3] if w[1] and w[2] else []
            dif.append((w, alt))
    print(f"{ano}: wiki {len(W)} jogos, banco {len(B)}; iguais {ok}; diferentes {len(dif)}")
    for w, alt in dif[:20]: print("   wiki", w, "| banco perto:", alt)
