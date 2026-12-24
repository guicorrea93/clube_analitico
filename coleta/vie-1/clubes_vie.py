"""Identidade dos clubes da liga vietnamita: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o nome do clube em vietnamita, com os acentos e sem o patrocinador do ano ("SHB.Đà Nẵng", "B.Bình
Dương", "Xi măng Hải Phòng" -> Đà Nẵng, Bình Dương, Hải Phòng), com o ano de fundação quando dois clubes têm o mesmo
nome (Công An Hà Nội (1956), Khánh Hòa (1976), Công An TP Hồ Chí Minh (1979), Hà Nội (1956)). As grafias mudam quase
todo ano (o patrocinador vem na frente do nome, "TCDK.SLNA", "DPM.Nam Dinh"); a chave tira os acentos, o "CLB." e a
cidade entre parênteses (menos no "Công An (Hà Nội)", em que a cidade é o clube).

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/vie-1/wikipedia/clubes/, consulta de 22/12/2026), pelas tabelas
dos artigos das temporadas (o artigo ligado a cada linha, casado com a tabela da RSSSF pelos números) e pela lista de
campeões da RSSSF (rsssf/vietchamp.html):
- troca de nome, o mesmo clube: Thành phố Hồ Chí Minh = Cảng Sài Gòn (até 2009; "Thép Miền Nam-Cảng Sài Gòn" de 2005 a
  2008) = Công An TP Hồ Chí Minh de 2025/26 (o artigo: "Cảng Sài Gòn between 1975 and 2009, and Hồ Chí Minh City between
  2009 and 2025"; em 2025 a polícia ficou com o clube e trocou o nome. Confirmado em 24/12/2026: a Wikipédia vi
  "Câu lạc bộ bóng đá Công an Thành phố Hồ Chí Minh (1975)" diz que o clube "mang tính kế thừa pháp lý từ CLB TP.HCM"
  (é o sucessor legal do CLB TP.HCM) e cita a Tuổi Trẻ de 14/07/2025, "VFF đồng ý đổi tên 3 CLB bóng đá của TP.HCM" (a
  VFF aprovou a troca de nome); o "CLB TP.HCM (2025)" de hoje é o antigo Bà Rịa-Vũng Tàu); Thể Công-Viettel = Quân Đội =
  Câu lạc bộ Quân đội = Viettel (em 2009 vendeu a vaga da 1ª divisão ao Thanh Hóa e recomeçou da 3ª divisão em 2012,
  com a história e os títulos: o vendedor continua); Hà Nội = Hà Nội T&T (2006); Hà Nội (1956) = Tổng cục Đường sắt =
  Đường sắt Việt Nam = LG-ACB = Hà Nội ACB (o artigo "Hà Nội F.C. (1956)": "can be traced back to the Railway Authority
  football club"; em 2012 jogou na vaga do Hòa Phát, que se fundiu a ele: a RSSSF chama de "Hòa Phát (Hà Nội)" em 2012.
  Confirmado em 24/12/2026 pela Wikipédia vi "Câu lạc bộ bóng đá Hà Nội (1956)": no fim de 2011 a empresa do Hà Nội ACB
  "tiếp quản" (assumiu) o Hòa Phát, que o dono tinha desfeito, jogou com a vaga dele e passou a se chamar CLB Hà Nội;
  o elenco antigo foi para o time B, o "Trẻ Hà Nội". É a fusão em que fica a história do Hà Nội ACB, regra 4);
  Công An TP Hồ Chí Minh (1979) = Ngân hàng Đông Á (2002 a 2004; "2002 (become Dong A Bank)"); Hải Phòng = Công An Hải
  Phòng (até 2002) = Thép Việt-Úc, Mitsustar, Xi măng, Vicem Hải Phòng; Thanh Hóa = Halida/Xi măng Công Thanh Thanh Hóa
  (o clube de 1962) = Lam Sơn/FLC/Đông Á Thanh Hóa (o atual entrou em 2010 na vaga do Viettel e o de 1962 se fundiu a
  ele, que fica com a história: "founded 1962". Confirmado em 24/12/2026 pela Wikipédia vi "Câu lạc bộ bóng đá Thanh
  Hóa": em 18/01/2010 a província "giải tán" (desfez) o Thanh Hóa e o "sáp nhập" (fundiu) ao Lam Sơn Thanh Hóa, que
  tinha a vaga do Viettel; o clube conta a fundação de 1962 e voltou ao nome antigo, regra 4); Bình Dương = Becamex
  Bình Dương = Becamex TP Hồ Chí Minh
  (2025/26); Bình Định = Pisico, Boss, Hoa Lâm, Topenland, Quy Nhơn Bình Định; Nam Định = Công nghiệp Hà Nam Ninh e os
  nomes de patrocinador (Sông Đà, Mikado, Đạm Phú Mỹ, Megastar, Dược Nam Hà, Thép Xanh); Long An = Gạch Đồng Tâm Long An
  = Đồng Tâm Long An; Đồng Tháp = Delta, Cao su (TĐCS) Đồng Tháp; Đà Nẵng = Quảng Nam-Đà Nẵng = SHB Đà Nẵng; Huế =
  Thừa Thiên Huế = Huda Huế; Quảng Nam = QNK Quảng Nam; Khánh Hòa = Sanna Khánh Hòa;
- separados: Công An Hà Nội (1956) ≠ Công An Hà Nội (o de 1956 foi extinto em 2002, "sold their participation slot to
  Vietnam Airlines", e refundado em 2008 como Công An Nhân Dân, o de hoje: a RSSSF conta os três títulos juntos;
  confirmado em 24/12/2026 pela Wikipédia vi "Câu lạc bộ bóng đá Công an Hà Nội": "Năm 2002, đội bị giải thể" (em 2002 o
  time foi extinto), "bị giải thể hoàn toàn" (extinto de todo), e "tái lập" (refundado) em 2022 com a vaga do Công An
  Nhân Dân, o clube de 2008 que a polícia de Hanói assumiu e renomeou);
  Hàng Không Việt Nam (2003, na vaga comprada do Công An Hà Nội) ≠ os dois; Khánh Hòa (1976, o Khatoco, extinto em 2012
  depois de vender a vaga ao Hải Phòng) ≠ Khánh Hòa (o Sanna, de 2013); Công An TP Hồ Chí Minh (1979) ≠ Vissai Ninh Bình
  (o clube foi comprado e levado para Ninh Bình em 2007: "bought by… VinaKansai cement company and moved to Ninh Bình")
  ≠ Ninh Bình (2025/26, o antigo Phù Đổng) ≠ Công An TP Hồ Chí Minh de 2025/26 (o Thành phố Hồ Chí Minh); Hòa Phát Hà
  Nội (até 2011) ≠ Hà Nội (1956); Sài Gòn (de 2016: o Hà Nội que se mudou para a Cidade de Ho Chi Minh em abril de 2016,
  o antigo time B do Thể Công) ≠ Hà Nội ≠ Xuân Thành Sài Gòn ≠ Navibank Sài Gòn; Hồng Lĩnh Hà Tĩnh (de 2019, o Hà Nội B
  levado para Hà Tĩnh) ≠ Hà Nội; PVF-CAND ≠ Công An Hà Nội;
  Công An Thanh Hóa (1986 a 1993/94) ≠ Thanh Hóa (2007 em diante): o artigo da temporada liga o Công An Thanh Hóa ao
  Thanh Hóa, mas a Wikipédia vi "Đội bóng đá Công an Thanh Hóa" diz que o time era da polícia da província, foi fundado
  em 1947 e "bị giải thể vào năm 1994" (extinto em 1994, depois de cair em 1993/94), e a vi "Câu lạc bộ bóng đá Thanh
  Hóa" diz "Năm 2000, Sở thể dục thể thao đã tái lập Đội bóng đá Thanh Hóa" (refundado em 2000 por outro dono, o órgão
  de esportes, na 3ª divisão): dois artigos, refundação = outro clube (decisão do Guilherme de 24/12/2026);
  Quân Khu 4 (2009, de Vinh, Nghệ An) ≠ Navibank Sài Gòn (2010 a 2012; "formerly known as Quân Khu 4"): a Thể thao & Văn
  hóa de 27/10/2009 ("QK4 được chuyển giao và mang tên mới NaviBank–Sài Gòn ở mùa 2010", web.archive.org/web/
  20091029232359/...) diz que o banco Nam Việt "tiếp nhận toàn bộ đội 1 QK4" (recebeu todo o time principal) e que "cái
  tên QK4 biến mất" (o nome sumiu); na vi, o Quân Khu 4 vai de 1998 a 2009 e o Navibank é fundado em 2009, com a sede
  levada de Vinh para a Cidade de Ho Chi Minh: dono e cidade novos = outro clube (decisão do Guilherme de 24/12/2026).
  O ogol de 2010 e 2011 ainda diz "Quan Khu 4": essas temporadas são do Navibank.
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, província, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "An Giang": ("Long Xuyên", "An Giang", "VIE"),
    "Bình Dương": ("Thủ Dầu Một", "Bình Dương", "VIE"),
    "Bình Định": ("Quy Nhơn", "Bình Định", "VIE"),
    "Cần Thơ": ("Cần Thơ", "Cần Thơ", "VIE"),
    "Công An Hà Nội": ("Hà Nội", "Hà Nội", "VIE"),
    "Công An Hà Nội (1956)": ("Hà Nội", "Hà Nội", "VIE"),
    "Công An TP Hồ Chí Minh (1979)": ("Thành phố Hồ Chí Minh", "Thành phố Hồ Chí Minh", "VIE"),
    "Đà Nẵng": ("Đà Nẵng", "Đà Nẵng", "VIE"),
    "Đồng Nai": ("Biên Hòa", "Đồng Nai", "VIE"),
    "Đồng Tháp": ("Cao Lãnh", "Đồng Tháp", "VIE"),
    "Hà Nội": ("Hà Nội", "Hà Nội", "VIE"),
    "Hà Nội (1956)": ("Hà Nội", "Hà Nội", "VIE"),
    "Hải Phòng": ("Hải Phòng", "Hải Phòng", "VIE"),
    "Hải Quan": ("Thành phố Hồ Chí Minh", "Thành phố Hồ Chí Minh", "VIE"),
    "Hàng Không Việt Nam": ("Hà Nội", "Hà Nội", "VIE"),
    "Hoàng Anh Gia Lai": ("Pleiku", "Gia Lai", "VIE"),
    "Hòa Phát Hà Nội": ("Hà Nội", "Hà Nội", "VIE"),
    "Hồng Lĩnh Hà Tĩnh": ("Hà Tĩnh", "Hà Tĩnh", "VIE"),
    "Huế": ("Huế", "Thừa Thiên Huế", "VIE"),
    "Khánh Hòa": ("Nha Trang", "Khánh Hòa", "VIE"),
    "Khánh Hòa (1976)": ("Nha Trang", "Khánh Hòa", "VIE"),
    "Kiên Giang": ("Rạch Giá", "Kiên Giang", "VIE"),
    "Lâm Đồng": ("Đà Lạt", "Lâm Đồng", "VIE"),
    "Long An": ("Tân An", "Long An", "VIE"),
    "Nam Định": ("Nam Định", "Nam Định", "VIE"),
    "Navibank Sài Gòn": ("Thành phố Hồ Chí Minh", "Thành phố Hồ Chí Minh", "VIE"),
    "Quân Khu 4": ("Vinh", "Nghệ An", "VIE"),
    "Công An Thanh Hóa": ("Thanh Hóa", "Thanh Hóa", "VIE"),
    "Ninh Bình": ("Ninh Bình", "Ninh Bình", "VIE"),
    "PVF-CAND": ("Hưng Yên", "Hưng Yên", "VIE"),
    "Quân Khu Thủ Đô": ("Hà Nội", "Hà Nội", "VIE"),
    "Quảng Nam": ("Tam Kỳ", "Quảng Nam", "VIE"),
    "Sài Gòn": ("Thành phố Hồ Chí Minh", "Thành phố Hồ Chí Minh", "VIE"),
    "Sở Công nghiệp TP Hồ Chí Minh": ("Thành phố Hồ Chí Minh", "Thành phố Hồ Chí Minh", "VIE"),
    "Sông Lam Nghệ An": ("Vinh", "Nghệ An", "VIE"),
    "Than Quảng Ninh": ("Cẩm Phả", "Quảng Ninh", "VIE"),
    "Than Quảng Ninh (1956)": ("Hạ Long", "Quảng Ninh", "VIE"),
    "Cảng Hải Phòng": ("Hải Phòng", "Hải Phòng", "VIE"),
    "Công Nhân Xây Dựng Hà Nội": ("Hà Nội", "Hà Nội", "VIE"),
    "Công Nhân Xây Dựng Hải Phòng": ("Hải Phòng", "Hải Phòng", "VIE"),
    "Dệt Nam Định": ("Nam Định", "Nam Định", "VIE"),
    "Lương Thực Thực Phẩm": ("Thành phố Hồ Chí Minh", "Thành phố Hồ Chí Minh", "VIE"),
    "Phòng Không": ("Hà Nội", "Hà Nội", "VIE"),
    "Quân Khu 3": ("Hải Phòng", "Hải Phòng", "VIE"),
    "Tây Ninh": ("Tây Ninh", "Tây Ninh", "VIE"),
    "Điện Hải Phòng": ("Hải Phòng", "Hải Phòng", "VIE"),
    "Gò Dầu": ("Gò Dầu", "Tây Ninh", "VIE"),
    "GTVT Hải Hưng": ("Hải Dương", "Hải Hưng", "VIE"),
    "Quân Khu 7": ("Thành phố Hồ Chí Minh", "Thành phố Hồ Chí Minh", "VIE"),
    "Công An Hà Bắc": ("Bắc Giang", "Hà Bắc", "VIE"),
    "Công An Quảng Nam-Đà Nẵng": ("Đà Nẵng", "Quảng Nam-Đà Nẵng", "VIE"),
    "Công Nghiệp Việt Trì Vĩnh Phú": ("Việt Trì", "Vĩnh Phú", "VIE"),
    "Thanh Niên Hà Nội": ("Hà Nội", "Hà Nội", "VIE"),
    "Thanh Hóa": ("Thanh Hóa", "Thanh Hóa", "VIE"),
    "Thành phố Hồ Chí Minh": ("Thành phố Hồ Chí Minh", "Thành phố Hồ Chí Minh", "VIE"),
    "Thể Công-Viettel": ("Hà Nội", "Hà Nội", "VIE"),
    "Tiền Giang": ("Mỹ Tho", "Tiền Giang", "VIE"),
    "Vĩnh Long": ("Vĩnh Long", "Vĩnh Long", "VIE"),
    "Vissai Ninh Bình": ("Ninh Bình", "Ninh Bình", "VIE"),
    "Xuân Thành Sài Gòn": ("Thành phố Hồ Chí Minh", "Thành phố Hồ Chí Minh", "VIE"),
}

# chave normalizada (sem acento, minúscula, sem o "CLB" e o "FC", sem a cidade entre parênteses; ., -, /, , e ' viram
# espaço) -> clube; as que dependem da temporada ficam em _pela_temporada
REGRAS: list[tuple[str, str]] = [
    (r"^(slna|p slna|tcdk slna|(p |tcdk )?song lam nghe an)$", "Sông Lam Nghệ An"),
    (r"^(hagl|ha gl|hoang anh( gl| gia lai)?|lpbank hoang anh gia lai)$", "Hoàng Anh Gia Lai"),
    (r"^(becamex binh duong|b binh duong|binh duong|binh doung|becamex (ho chi minh city|thanh pho ho chi minh))$", "Bình Dương"),
    (r"^(da nang|shb da ?nang|saigon hanoi bank da nang|quang nam da nang)$", "Đà Nẵng"),
    (r"^(nam dinh|song da nam dinh|sd nam dinh|(gm )?m(ikado)? ?nam dinh|gm m nam dinh|gm mikado nam dinh|dpm nam dinh|"
     r"dam phu my nam dinh|megastar? nam dinh|dnh nam dinh|duoc nam ha nam dinh|thep xanh nam dinh|"
     r"cong nghiep ha nam ninh|cn ha nam ninh)$", "Nam Định"),
    (r"^(long an|gach (dong|tong) tam( long an)?|gdt( la)?|dong tam long an|dt long an)$", "Long An"),
    (r"^(dong thap|delta dong thap|td cao su dong thap|tdcs dong thap|cao su dong thap|cs dong thap)$", "Đồng Tháp"),
    (r"^(the cong|the cong v|the cong viettel|viettel|quan doi|cau lac bo quan doi|clbqd)$", "Thể Công-Viettel"),
    (r"^(ha noi t&t|hanoi t&t|t&t ha noi)$", "Hà Nội"),
    (r"^((t|tong) ?cuc duong sat|duong sat viet nam|acb|ha noi acb|hn acb|lg acb( ha noi)?|lg (ha noi|hn) acb)$", "Hà Nội (1956)"),
    (r"^(hang khong viet nam|vietnam airlines)$", "Hàng Không Việt Nam"),
    (r"^(cang sai ?gon|thep mien nam cang sai gon|thep mn csg|tmn csg|tp hcm|thanh pho ho chi minh|ho chi minh city|"
     r"cong an (thanh pho (hcm|ho chi minh)|ho chi minh city))$", "Thành phố Hồ Chí Minh"),
    (r"^(cong an (hcmc|tp hcm|tp ho chi minh)|dong a|dong a bank|(ngan|nhan) hang dong a|nhda thep pomina)$",
     "Công An TP Hồ Chí Minh (1979)"),
    (r"^(cong an (hai phong|haiphong|haiph)|hai phong|haiphong|xi mang hai phong|xm hai phong|(xm )?vicem hai phong|"
     r"thep viet uc hai phong|mh hai phong|mitsu haier hai phong|mi(t)?sustar hai phong)$", "Hải Phòng"),
    (r"^(thanh hoa|halida thanh hoa|h thanh hoa|xmct thanh hoa|lam son thanh hoa|ls thanh hoa|flc thanh hoa|"
     r"dong a thanh hoa)$", "Thanh Hóa"),
    (r"^(khatoco khanh hoa|k khanh hoa)$", "Khánh Hòa (1976)"),
    (r"^sanna khanh hoa( bvn)?$", "Khánh Hòa"),
    (r"^((p|pisico|b|boss|hl|hoa lam|topenland|merryland quy nhon|quy nhon) )?binh dinh$", "Bình Định"),
    (r"^(hue|thua thien( hue)?|huda hue)$", "Huế"),
    (r"^(qnk )?quang nam$", "Quảng Nam"),
    (r"^(than )?quang ninh$", "Than Quảng Ninh"),
    (r"^(xskt )?can ?tho$", "Cần Thơ"),
    (r"^dong nai$", "Đồng Nai"),
    (r"^thep pomina (tg|tien giang)$", "Tiền Giang"),
    (r"^(hung vuong )?an giang$", "An Giang"),
    (r"^(k|kienlongbank) kien giang$|^kien giang$", "Kiên Giang"),
    (r"^(navibank sai ?gon|quan khu 4)$", "Navibank Sài Gòn"),
    (r"^(sai gon xt|xm xt sai gon|xuan thanh sai gon)$", "Xuân Thành Sài Gòn"),
    (r"^(vissai ninh binh|v ninh binh|xm (the vissai|tv) ninh binh)$", "Vissai Ninh Bình"),
    (r"^hong linh ha tinh$", "Hồng Lĩnh Hà Tĩnh"),
    (r"^pvf (cand|cong an nhan dan)$", "PVF-CAND"),
    (r"^cong an nhan dan$", "Công An Hà Nội"),   # o ogol, com o nome de 2008 a 2022
    (r"^hai quan$", "Hải Quan"),
    (r"^lam dong$", "Lâm Đồng"),
    (r"^vinh long$", "Vĩnh Long"),
    (r"^quan khu thu do$", "Quân Khu Thủ Đô"),
    (r"^so (cong|cang) nghiep( tp hcm)?$|^so cn( tp hcm)?$", "Sở Công nghiệp TP Hồ Chí Minh"),   # "So Cang" (1984)
    # os dos anos 80 (RSSSF; nomes sem os acentos)
    (r"^(c ?nhan|cong nhan|cn) nghia b(inh)?$", "Bình Định"),   # o "Nghĩa Bình Workers (1980)" do artigo
    (r"^cang hai phong$", "Cảng Hải Phòng"),
    (r"^cn h ?a? nam ninh$", "Nam Định"),   # "CN Hµ Nam Ninh" (1982/83)
    (r"^(cn|cong nghiep) thuc pham$|^l(uong)? thuc thuc ph(am)?$", "Lương Thực Thực Phẩm"),
    (r"^(cnxd|cong nhan xay dung|cong nghiep xay dung) ha noi$|^cong nghiep xay dung$", "Công Nhân Xây Dựng Hà Nội"),
    (r"^(cnxd|cong nhan xay dung) hai phong$", "Công Nhân Xây Dựng Hải Phòng"),
    (r"^det nam dinh$", "Dệt Nam Định"),
    (r"^phong khong$", "Phòng Không"),
    (r"^phu khanh$", "Khánh Hòa (1976)"),   # "founded 1976 as Phú Khánh"
    (r"^quan khu 3$", "Quân Khu 3"),
    (r"^tay ninh$", "Tây Ninh"),
    (r"^tien giang$", "Tiền Giang"),
    # os de 1986 a 1996 (Wikipédia)
    (r"^(cong an|ca) thanh hoa$", "Công An Thanh Hóa"),   # o artigo da temporada liga ao Thanh Hóa (outro clube)
    (r"^cong nghiep tp hcm$", "Sở Công nghiệp TP Hồ Chí Minh"),
    (r"^cn xay dung ha noi$", "Công Nhân Xây Dựng Hà Nội"),
    (r"^song lam nghe tinh$", "Sông Lam Nghệ An"),
    (r"^song be$", "Bình Dương"),   # "founded 1976 as Sông Bé"
    (r"^quang nam danang$", "Đà Nẵng"),
    (r"^duong sat vn$", "Hà Nội (1956)"),
    (r"^ca hai phong$", "Hải Phòng"),
    (r"^ca tp hcm$", "Công An TP Hồ Chí Minh (1979)"),
    (r"^dien hai phong$", "Điện Hải Phòng"),
    (r"^go dau$", "Gò Dầu"),
    (r"^gtvt hai hung$", "GTVT Hải Hưng"),
    (r"^quan khu 7$", "Quân Khu 7"),
    (r"^cong an ha bac$", "Công An Hà Bắc"),
    (r"^cong an quang nam da nang$", "Công An Quảng Nam-Đà Nẵng"),
    (r"^cn viet tri vinh phu$", "Công Nghiệp Việt Trì Vĩnh Phú"),
    (r"^thanh nien ha noi$", "Thanh Niên Hà Nội"),
]


def chave(nome: str) -> str:
    s = nome.replace("Đ", "D").replace("đ", "d").replace("Ð", "D")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()
    m = re.match(r"^(.*?)\s*\(([^)]*)\)\s*$", s)
    if m:   # "Cong An (Ha Noi)": a cidade é o clube; nos outros, sai
        s = f"{m.group(1)} {m.group(2)}" if re.fullmatch(r"cong an", m.group(1).strip()) else m.group(1)
    s = re.sub(r"[.\-/,']", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"^clb\s+", "", s)
    s = re.sub(r"\s+(fc|f c)$", "", s)
    return s


def _pela_temporada(k: str, tp: str | None) -> str | None:
    tp = tp or ""
    if re.fullmatch(r"cong an (ha noi|hanoi)", k):   # o de 1956 até 2002; o refundado (2008) de 2023 em diante
        return "Công An Hà Nội (1956)" if tp < "2003" else "Công An Hà Nội"
    if k in ("ha noi", "hanoi"):
        # 2012: o Hà Nội (1956), na vaga do Hòa Phát (Wikipédia, ogol); 2016: o Hà Nội que virou Sài Gòn depois de 4
        # jogos (os jogos da RSSSF; o Hà Nội T&T vem como "Hà Nội T&T"); nos outros anos, o Hà Nội (ex-T&T)
        return "Hà Nội (1956)" if tp == "2012" else "Sài Gòn" if tp == "2016" else "Hà Nội"
    if re.fullmatch(r"hoa phat( ha noi| hn)?|hp (hn|ha noi)", k):   # 2012: a vaga do Hòa Phát, com o Hà Nội (1956)
        return "Hà Nội (1956)" if tp == "2012" else "Hòa Phát Hà Nội"
    if re.fullmatch(r"(than |cong nhan )?(quang|qung) ninh", k):   # "Công Nhân Quảng Ninh" (1991): o artigo do Than QN   # o de 1956 (extinto em 1991) e o refundado em 1994
        return "Than Quảng Ninh (1956)" if tp < "1994" else "Than Quảng Ninh"
    if k == "khanh hoa":   # o de 1976 até 2012; o Sanna (2013) em 2023/24
        return "Khánh Hòa (1976)" if tp < "2013" else "Khánh Hòa"
    if k == "thanh pho hcm":   # 2025/26: o Becamex TP HCM (o ex-Bình Dương) nas rodadas; antes, o Thành phố Hồ Chí Minh
        return "Bình Dương" if tp >= "2025/26" else "Thành phố Hồ Chí Minh"
    if k == "ninh binh":   # o ogol: o Vissai até 2014; o Ninh Bình (ex-Phù Đổng) em 2025/26
        return "Ninh Bình" if tp >= "2025/26" else "Vissai Ninh Bình"
    if re.fullmatch(r"sai ?gon", k):   # o ogol de 2012: o Xuân Thành Sài Gòn; de 2016 em diante, o Sài Gòn
        return "Xuân Thành Sài Gòn" if tp == "2012" else "Sài Gòn"
    return None


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp`."""
    k = chave(nome)
    c = _pela_temporada(k, tp)
    if c:
        return c
    for rx, c in REGRAS:
        if re.search(rx, k):
            return _separado(c, tp)
    return None


def _separado(c: str, tp: str | None) -> str:
    """Os clubes separados pela temporada (decisão do Guilherme de 24/12/2026): o Thanh Hóa antes da refundação de 2000
    é o Công An Thanh Hóa (extinto em 1994); o Navibank Sài Gòn de 2009 é o Quân Khu 4."""
    tp = tp or ""
    if c == "Thanh Hóa" and tp and tp < "2000":
        return "Công An Thanh Hóa"
    if c == "Navibank Sài Gòn" and tp == "2009":
        return "Quân Khu 4"
    return c
