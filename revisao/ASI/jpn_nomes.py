JA = [("ヴェルディ","Tokyo Verdy"),("読売","Tokyo Verdy"),("鹿島","Kashima Antlers"),("住友","Kashima Antlers"),("清水","Shimizu S-Pulse"),
("フリューゲルス","Yokohama Flügels"),("全日空","Yokohama Flügels"),("横浜FC","Yokohama FC"),("横浜F・マリノス","Yokohama F. Marinos"),("横浜マリノス","Yokohama F. Marinos"),("日産","Yokohama F. Marinos"),
("広島","Sanfrecce Hiroshima"),("東洋","Sanfrecce Hiroshima"),("マツダ","Sanfrecce Hiroshima"),("ガンバ","Gamba Osaka"),("G大阪","Gamba Osaka"),("松下","Gamba Osaka"),
("ジェフ","JEF United Chiba"),("市原","JEF United Chiba"),("千葉","JEF United Chiba"),("古河","JEF United Chiba"),("名古屋グランパス","Nagoya Grampus"),("トヨタ","Nagoya Grampus"),("名古屋相互","Nagoya Bank"),
("浦和","Urawa Reds"),("三菱","Urawa Reds"),("ジュビロ","Júbilo Iwata"),("磐田","Júbilo Iwata"),("ヤマハ","Júbilo Iwata"),("ベルマーレ","Shonan Bellmare"),("湘南","Shonan Bellmare"),("平塚","Shonan Bellmare"),("フジタ","Shonan Bellmare"),("藤和","Shonan Bellmare"),
("柏","Kashiwa Reysol"),("日立","Kashiwa Reysol"),("セレッソ","Cerezo Osaka"),("C大阪","Cerezo Osaka"),("ヤンマー","Cerezo Osaka"),("京都","Kyoto Sanga"),("アビスパ","Avispa Fukuoka"),("福岡","Avispa Fukuoka"),
("コンサドーレ","Consadole Sapporo"),("札幌","Consadole Sapporo"),("東芝","Consadole Sapporo"),("ヴィッセル","Vissel Kobe"),("神戸","Vissel Kobe"),("FC東京","FC Tokyo"),("川崎フロンターレ","Kawasaki Frontale"),("川崎F","Kawasaki Frontale"),("富士通","Kawasaki Frontale"),
("仙台","Vegalta Sendai"),("ベガルタ","Vegalta Sendai"),("大分","Oita Trinita"),("新潟","Albirex Niigata"),("大宮","Omiya Ardija"),("甲府","Ventforet Kofu"),("山形","Montedio Yamagata"),("鳥栖","Sagan Tosu"),("徳島","Tokushima Vortis"),("松本","Matsumoto Yamaga"),
("長崎","V-Varen Nagasaki"),("町田","Machida Zelvia"),("岡山","Fagiano Okayama"),("八幡","Nippon Steel Yawata"),("新日本製鐵","Nippon Steel Yawata"),("新日鐵","Nippon Steel Yawata"),("鋼管","NKK"),("NKK","NKK"),("本田","Honda FC"),("ホンダ","Honda FC"),
("田辺","Tanabe Pharmaceuticals"),("豊田","Toyoda ALW"),("永大","Eidai Industries"),("V川崎","Tokyo Verdy"),("東京V","Tokyo Verdy")]
def ja(n):
    n = n.replace("[[","").replace("]]","")
    if "|" in n: n = n.split("|")[-1]
    for k, v in JA:
        if k in n: return v
    return None
EN = [("Antlers","Kashima Antlers"),("F Marinos","Yokohama F. Marinos"),("Marinos","Yokohama F. Marinos"),("Flugels","Yokohama Flügels"),("Flügels","Yokohama Flügels"),("Reysol","Kashiwa Reysol"),
("Jubilo","Júbilo Iwata"),("Júbilo","Júbilo Iwata"),("Cerezo","Cerezo Osaka"),("Gamba","Gamba Osaka"),("FC Tokyo","FC Tokyo"),("S-Pulse","Shimizu S-Pulse"),("Grampus","Nagoya Grampus"),("Verdy","Tokyo Verdy"),
("Sanfrecce","Sanfrecce Hiroshima"),("Avispa","Avispa Fukuoka"),("Vissel","Vissel Kobe"),("JEF","JEF United Chiba"),("Sanga","Kyoto Sanga"),("Frontale","Kawasaki Frontale"),("Reds","Urawa Reds"),
("Bellmare","Shonan Bellmare"),("Consadole","Consadole Sapporo"),("Vegalta","Vegalta Sendai"),("Trinita","Oita Trinita"),("Albirex","Albirex Niigata"),("Ardija","Omiya Ardija"),("Ventforet","Ventforet Kofu"),
("Yokohama FC","Yokohama FC"),("Montedio","Montedio Yamagata"),("Sagan","Sagan Tosu"),("Vortis","Tokushima Vortis"),("Yamaga","Matsumoto Yamaga"),("V-Varen","V-Varen Nagasaki"),("Zelvia","Machida Zelvia"),("Fagiano","Fagiano Okayama")]
def nome(n):
    r = ja(n)
    if r: return r
    for k, v in EN:
        if k.lower() in n.lower(): return v
    return None
