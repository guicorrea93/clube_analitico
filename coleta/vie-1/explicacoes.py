"""Correções e casos especiais da liga vietnamita, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo: chave (temporada, mandante, visitante) -> {"gm", "gv" (o placar dado), "campo"
  (o de campo, quando o ogol tem outro), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF (ou a da Wikipédia, em 1997) e os jogos que ficam (explicadas), por
  temporada (a chave "temporada/assunto" para uma segunda nota).
- MANDO_CORRIGE: jogos da RSSSF com o mando trocado (a prova de outra fonte).
- VFF_CORRIGE, VFF_CANCELADOS: os jogos do PDF da federação (vff.py, 1997 e 1998) com o placar errado e os de resultado
  cancelado (pendências de fonte de 25/12/2026).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("1999/00", 1): ("14.Vinh Long (Vinh Long)              13  0  4  9  7-23  4",
                     "   Vinh Long (Vinh Long): 13 jogos, 0-4-9, 7-23, 4 pontos",
                     "o retrospecto do Vĩnh Long antes da anulação (\"their playing record was\") vem como uma 14ª linha "
                     "logo depois da tabela final e entrava nela: vira texto"),
    ("2007", 1): ("[abandoned at 2-0 in 66'; result \n  [A Vy 15, Helio 59]                    apparently stood]",
                  "[abandoned at 2-0 in 66'; result stood]\n  [A Vy 15, Helio 59]",
                  "a nota do TMN.CSG 2-0 H.Thanh Hoa (abandonado aos 66 minutos, \"result apparently stood\") vem partida "
                  "em duas linhas, com os autores no meio: o jogo ficava de fora como abandonado"),
    ("2004", 1): ("Van Ngân 90}", "Van Ngân 90]",
                  "6ª rodada: o colchete dos autores do Đồng Tháp 2-0 Thể Công fechado com \"}\" engolia o título da 7ª "
                  "rodada, que ficava com a data da 6ª"),
    # as páginas de 2004 a 2006 (UTF-16) trazem "?" no lugar do "ỳ" de Huỳnh (o único nome vietnamita com "Hu?nh") e do
    # "ấ" de Tuấn
    ("2004", 2): ("Hu?nh", "Huỳnh", "\"?\" no lugar do \"ỳ\" (Huỳnh)"),
    ("2004", 3): ("Anh Tu?n", "Anh Tuấn", "\"?\" no lugar do \"ấ\" (Tuấn)"),
    ("2005", 1): ("Hu?nh", "Huỳnh", "\"?\" no lugar do \"ỳ\" (Huỳnh)"),
    ("2006", 1): ("Hu?nh", "Huỳnh", "\"?\" no lugar do \"ỳ\" (Huỳnh)"),
    ("1980", 1): ("Cang Hai Phong  0-0 1-1 Phong khong     ", "Cang Hai Phong  0-0 1-1 An Giang     ",
                  "grupo B, rodadas 2 e 7: o Phòng Không aparece duas vezes nas rodadas (também em \"Phong khong 1-0 0-0 "
                  "So CN TP.HCM\") e o An Giang nenhuma; com o An Giang, as tabelas dos dois fecham com a da RSSSF"),
    ("2023", 1): ("HHoàng Anh Gia Lai     1-1", "Hoàng Anh Gia Lai     1-1", "o \"H\" dobrado no Hoàng Anh Gia Lai"),
}
# jogos do PDF da VFF (vff.py) com o placar errado: chave (temporada, mandante, visitante) -> {"gm", "gv", "motivo"}
VFF_CORRIGE: dict = {
    ("1998", "Nam Định", "Hải Phòng"): {
        "gm": 1, "gv": 0,
        "motivo": "placar da Wikipédia vi (1/3/1998, gol de Văn Tuấn aos 21', com o relatório da época, vnn.vn); o PDF "
                  "da VFF dá 0-1; com o 1-0, o Nam Định e o Công An Hải Phòng fecham a tabela"},
    ("1998", "Thể Công-Viettel", "Công An TP Hồ Chí Minh (1979)"): {
        "gm": 3, "gv": 1,
        "motivo": "placar da Wikipédia vi (11/6/1998, gols de Mạnh Dũng, Minh Tiến e Việt Hoàng; Sỹ Thành); o PDF da VFF "
                  "dá o placar ao contrário (1-3); com o 3-1, o Thể Công e o Công An TP Hồ Chí Minh fecham a tabela"},
}
# jogos do PDF da VFF com o resultado cancelado pela organização (ficam fora, como os anulados): chave (temporada,
# mandante, visitante) -> motivo
VFF_CANCELADOS: dict = {
    ("1998", "Công An Hà Nội (1956)", "Hải Phòng"): "15ª rodada, 0-1, resultado cancelado e 3 pontos a menos ao Công An "
                                                     "Hà Nội",
    ("1998", "Bình Dương", "Nam Định"): "13ª rodada, 0-0, resultado cancelado",
    ("1998", "Bình Dương", "Khánh Hòa (1976)"): "17ª rodada, 4-4, resultado cancelado (e 2 pontos a menos ao Bình Dương)",
}
# jogos da RSSSF com o mando trocado: chave (temporada, data, mandante, visitante na RSSSF) -> motivo (o placar de cada
# clube não muda)
MANDO_CORRIGE: dict = {
    ("1999/00", "2000-03-19", "Đà Nẵng", "Công An Hà Nội (1956)"):
        "mando da Wikipédia vi (17ª rodada, 19/3/2000, Công An Hà Nội 3-0 Đà Nẵng no estádio Hàng Đẫy, de Hanói); a RSSSF "
        "dá os dois jogos do par com o Đà Nẵng em casa (\"Da Nang 0-3 Cong An Hanoi\", \"earlier erroneously reported "
        "3-0\"); a ida foi em Đà Nẵng (1-1, 8/12/1999, estádio Chi Lăng)",
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
AWD_SEM_GOLS: set = set()
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA: dict = {}
# o vice da lista de campeões da RSSSF trocado por outra fonte: temporada -> (vice, motivo)
# 1991 conferido em 24/12/2026: o Vietnamnet de 01/11/2004 ("Giải VĐQG 1991", web.archive.org/web/20051110073728/
# http://thethao.vietnamnet.vn/lichsu/vlegue/2004/10/336484/) dá "Bán kết: Công an Hải Phòng 2-2 Hải Quan (8/9 pen)"
# e "Chung kết: Hải Quan 2-2 Quảng Nam Đà Nẵng (3/2 pen)": o vice é o Quảng Nam-Đà Nẵng. Confirmado em 25/12/2026 pelo
# PDF da federação (vff.org.vn/uploads/docs/1991.pdf, data/coleta/vie-1/vff/1991.txt): "Công an Hải Phòng - Hải Quan
# (8/9 pen) 2-2" na semifinal e "Chung kết: Hải Quan 2-2 Quảng Nam Đà Nẵng (Hải Quan thắng 3-2 sau loạt đá luân lưu".
VICE: dict = {
    "1991": ("Đà Nẵng", "a lista da RSSSF dá a final Hải Quan 2-0 Công an (Hải Phòng), e a página dela de 1991 é confusa "
                        "(\"Quang Nam (?!)\", \"Winners: Quang Nam\" na segunda fase); a Wikipédia dá a final em 9/6/1991, "
                        "Hải Quan 2-2 Quảng Nam-Đà Nẵng, 3-2 nos pênaltis, com os autores, o público (25.000) e o link "
                        "do registro, e o Hải Phòng eliminado na semifinal (2-2, 8-9 nos pênaltis pelo Hải Quan), como o "
                        "PDF da federação (VFF) e o Vietnamnet de 2004: o vice é o Quảng Nam-Đà Nẵng (o Đà Nẵng)"),
}
TABELA_RSSSF: dict = {
    "1997": "os 132 jogos do PDF da VFF fecham a tabela da Wikipédia em 10 clubes; o An Giang (8-4-10, 27-38 nos jogos; "
            "7-4-11, 25-40 na tabela) e o Lâm Đồng (10-2-10, 25-28; 11-2-9, 26-25) não fecham. As 7 primeiras rodadas do "
            "PDF fecham com a tabela de junho da RSSSF nos 12 clubes (o An Giang 2-0 Lâm Đồng da 2ª rodada está nela), e a "
            "tabela do próprio PDF dá outros números aos dois (An Giang 6-4-12, 25-41; Lâm Đồng 11-2-9, 27-26): sem outra "
            "fonte, ficam os jogos e a tabela da Wikipédia",
    "1982/83": "os jogos da RSSSF não fecham as tabelas dela em três pares da primeira fase (Công Nhân Xây Dựng Hà Nội x Quân "
               "Khu Thủ Đô, Nam Định x Quân Khu 3, Sở Công nghiệp x Hải Quan: um empate na lista que seria outro placar na "
               "tabela); a tabela agregada dá 23 jogos ao Cảng Hải Phòng e 21 ao Cảng Sài Gòn, e os jogos, o contrário; "
               "sem outra fonte, ficam os jogos e a ordem da tabela agregada",
    "1984": "a tabela agregada da RSSSF diz ignorar os pênaltis, mas conta como vitória e derrota os empates da segunda fase "
            "e da repescagem decididos nos pênaltis (11 clubes com 1 a 3 empates a menos que os jogos); ficam os jogos "
            "(com os pênaltis) e a ordem da tabela agregada",
    "1985": "os jogos da RSSSF não fecham as tabelas dela em 6 clubes da primeira fase e 4 da repescagem do rebaixamento (gols "
            "a mais; na repescagem, o Than Quảng Ninh com 4 vitórias nos jogos e 3 na tabela); sem outra fonte, ficam os "
            "jogos e a ordem da tabela agregada",
    "1999/00": "a RSSSF dá os dois jogos entre Đà Nẵng e Công An Hà Nội (1956) com o Đà Nẵng em casa (1-1 em 8/12 e 0-3 em "
               "19/3, \"earlier erroneously reported 3-0\"); a Wikipédia vi dá o de 19/3 em Hanói (Công An Hà Nội 3-0 Đà "
               "Nẵng, estádio Hàng Đẫy): fica o mando dela (MANDO_CORRIGE), com o mesmo placar",
    "2003": "os jogos da RSSSF dão ao Ngân hàng Đông Á (o Công An TP Hồ Chí Minh) 23-25 nos gols, e a tabela dela, 22-24 "
            "(um empate por 1-1 na lista que seria 0-0 na tabela); sem outra fonte, ficam os jogos",
    "2008": "o Sông Lam Nghệ An perdeu 1 ponto e levou 3 gols a mais na tabela (RSSSF: \"1 point deducted and given 3 "
            "additional goals against\"): os jogos dão 46-35, a tabela 46-38; a tabela da Wikipédia de 2008 tem outros "
            "gols em 8 clubes (a da RSSSF fecha com os jogos)",
    "2009": "o ogol e a tabela da Wikipédia dão Đà Nẵng 2-0 Nam Định (2/8) e a RSSSF, 2-1, que fecha a tabela dela; o ogol "
            "dá Hải Phòng 1-2 Bình Dương (18ª rodada) e a RSSSF, 0-3, sem nota (talvez um jogo dado), que também fecha a "
            "tabela; ficam os jogos da RSSSF",
    "2012": "a RSSSF não tem os jogos; os do ogol (conferidos com a matriz da Wikipédia, que bate em todos) dão 1 gol a menos "
            "pró e contra ao Sông Lam Nghệ An, ao Hà Nội (1956), ao Kiên Giang e ao Khánh Hòa (1976) do que a tabela da "
            "RSSSF; a tabela da Wikipédia bate com os jogos no Sông Lam Nghệ An e no Khánh Hòa",
}
