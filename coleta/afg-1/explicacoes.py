"""Correções e casos especiais da liga do Afeganistão, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação da página da RSSSF, corrigidos antes da leitura: chave (temporada, nº) -> (texto
  da página, texto corrigido, motivo).
- JOGO_CORRIGE: jogos da RSSSF com mando ou placar a corrigir: chave (temporada, data, mandante, visitante) -> {"gm",
  "gv", "mandante", "visitante" (os que mudam), "motivo"}.
- TABELA_RSSSF: as diferenças das outras fontes que ficam explicadas, por temporada (a tabela da RSSSF fecha com os jogos
  da RSSSF em todas as edições com os jogos inteiros).
- ARTILHEIRO: o artilheiro publicado, só onde duas fontes se conferem (D-75); SEM_ARTILHEIRO: os anos com o artilheiro
  de uma fonte só (o quadro do artigo da temporada na Wikipédia), com o motivo.
- REBAIXADO: a marca de rebaixado que muda em relação à coluna da tabela da RSSSF (só com prova): (temporada, clube) ->
  (rebaixado?, nota); REBAIXADO_FORA: os rebaixados da edição sem a tabela (sem posição e sem números).
- NOME_JOGADOR: grafias do mesmo autor no mesmo clube e na mesma temporada: (temporada, clube, grafia) -> a grafia única.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2013", 1): (" 4.De Spinghar Bazan FC", " 3.De Spinghar Bazan FC",
                  "grupo 1: a tabela dá \"4.\" ao De Spinghar Bazan (3 pontos) e \"3.\" ao Mawjhai Amu (1 ponto), nessa "
                  "ordem; pelos pontos e pela Wikipédia o De Spinghar Bazan é o 3º e o Mawjhai Amu o 4º"),
    ("2013", 2): (" 3.Mawjhai Amu FC", " 4.Mawjhai Amu FC", "grupo 1: a outra metade da troca das posições"),
}
_VOLTA_2013 = ("ida e volta nas semifinais, todos os jogos no estádio de Cabul: a RSSSF e a Wikipédia repetem no jogo "
               "de volta o mandante do jogo de ida; o ogol dá o mando trocado, como em todas as outras semifinais de ida e "
               "volta (2014 a 2017)")
JOGO_CORRIGE: dict = {
    ("2013", "2013-10-06", "Toofan Harirod", "Shaheen Asmayee"): {
        "mandante": "Shaheen Asmayee", "visitante": "Toofan Harirod", "gm": 3, "gv": 0,
        "motivo": _VOLTA_2013 + " (Shaheen Asmayee 3-0 Toofan Harirod, 06/10/2013)"},
    ("2013", "2013-10-07", "Oqaban Hindukush", "Simorgh Alborz"): {
        "mandante": "Simorgh Alborz", "visitante": "Oqaban Hindukush", "gm": 3, "gv": 1,
        "motivo": _VOLTA_2013 + " (Simorgh Alborz 3-1 Oqaban Hindukush, 07/10/2013, com prorrogação)"},
}
TABELA_RSSSF: dict = {
    "2013": "a tabela da Wikipédia dá 0-2-1 ao Mawjhai Amu no grupo 1 (com 1 ponto: a soma não fecha) e 8-2 de gols ao "
            "Oqaban Hindukush no grupo 2; a RSSSF dá 0-1-2 e 8-3, que os jogos confirmam (Simorgh 2-2 Mawjhai, Toofan "
            "3-0 Mawjhai, Mawjhai 1-2 Spinghar; Shaheen 1-1 Oqaban, Maiwand 1-2 Oqaban, Abasin 1-5 Oqaban); o ogol dá "
            "Simorgh Alborz 12-0 Mawjhai Amu (29/08; a RSSSF e a caixa da Wikipédia 2-2, que fecha a tabela) e só tem o "
            "Shaheen 3-1 Oqaban anulado de 23/08, sem o jogo de novo de 23/09; fica a RSSSF",
    "2014": "a caixa de jogo e a tabela da Wikipédia dão Toofan Harirod 0-2 De Maiwand Atalan (11/09); a RSSSF e o ogol "
            "dão 0-1, que fecha a tabela da RSSSF; a Wikipédia também dá 10 gols sofridos ao Mawjhai Amu (a RSSSF 9, que "
            "os jogos confirmam: Oqaban 5-2, Shaheen 4-2 e 2-0 no Abasin); fica a RSSSF",
    "2015": "a tabela da Wikipédia dá 2-1-0 ao Mawjhai Amu e 1-1-2 em 3 jogos ao Oqaban Hindukush no grupo A, e 2 pontos "
            "ao Simorgh Alborz (1-0-2) no grupo B (as somas não fecham); a RSSSF dá 1-1-1, 1-1-1 e 3 pontos, que os jogos "
            "(os mesmos 18 placares no ogol e nas caixas da Wikipédia) confirmam; fica a RSSSF",
    "2024/25": "a matriz de resultados da Wikipédia (de um turno, com cada par numa casa só) dá 1-2 no Jawanan Perozi x "
               "Abu Muslim de 30/12 (a RSSSF 2-3) e põe o Adalat 2-3 Khurasan de 07/01 na casa do Khurasan; a tabela da "
               "Wikipédia é igual à da RSSSF, que fecha com os jogos da RSSSF; fica a RSSSF",
    "2025": "a tabela da Wikipédia dá 10-11 de gols ao Khurasan (a RSSSF 9-10, que os 9 jogos da RSSSF confirmam); fica "
            "a RSSSF",
}
# D-75 (artilheiro só com duas fontes que se conferem), conferido em 30/12/2026: todos os artilheiros vinham só do quadro
# do artigo da temporada na Wikipédia; nenhuma 2ª fonte achada (RSSSF: só a lista de 2024, de uma liga regional; o site
# da Afghan Premier League, arquivado, não abriu no Web Archive; busca na web). Saem para SEM_ARTILHEIRO.
ARTILHEIRO: dict = {}
_W = "só a Wikipédia ({a}, quadro: {q}); nenhuma 2ª fonte"
SEM_ARTILHEIRO: dict = {
    "2012": _W.format(a="2012 Afghan Premier League", q="Hamidullah Karimi, 9"),
    "2013": _W.format(a="2013 Afghan Premier League", q="Hamidullah Karimi e Hashmatullah Barakzai, 7 cada"),
    "2014": _W.format(a="2014 Afghan Premier League", q="M. Riza Rizayee, 6"),
    "2015": _W.format(a="2015 Afghan Premier League", q="Mustafa Afshar, 5"),
    "2020": _W.format(a="2020 Afghan Premier League", q="Javid Mirzad e Mostafa Rezaei, 3 cada"),
    "2024/25": _W.format(a="2024–25 Afghanistan Champions League", q="Farhad Alizada, Sorkh Poshan, 18"),
    "2025": _W.format(a="2025 Afghanistan Champions League", q="Farhad Alizada, Abu Muslim, 9"),
}
# código comum (e) (AFG1-001, 02/01/2027): os rebaixados de 2021, sem a tabela
REBAIXADO_FORA: dict = {
    "2021": [(c, "posição desconhecida; rebaixado: RSSSF (afgh2021: \"Relegated: Jabal Siraj (Parwan), Jawanan "
                 "(Laghman)\")") for c in ("Jabal Siraj", "Jawanan de Laghman")],
}
# código comum (d), 02/01/2027: grafias do mesmo autor no mesmo clube e temporada (letra a mais ou trocada nas caixas da
# Wikipédia). Ficam separados (na dúvida): os nomes curtos sem prova (Riza Rizayee / Rizayee, Barakzai / Hashmatullah
# Barakzai, Muhammadi / Samiullah Muhammadi, M.Sohrab Afghan / Sohrab Afghan, Ahmad Nabi Moqadas / Nabi Moqadas) e
# Khalid / Khalil Ahmad Ahmadi (dois nomes diferentes)
NOME_JOGADOR: dict = {
    ("2015", "De Spin Ghar Bazan", "Faqeer Husain Himati"): "Faqeer Hussain Himati",
    ("2024", "Adalat", "Abdul Ali Wahedi"): "Abdul Ali Wahidi",
    ("2024", "Mawj Sahel", "Esmat Hadfmand"): "Esmat Hadafmand",
}
REBAIXADO: dict = {
    ("2024/25", "Adalat"): (True, "rebaixado: a RSSSF (afgh2025) dá \"Relegated\" na 2ª tabela final da página (a 1ª, do "
                                  "começo, não tem as notas) e o clube não está na liga de 2025"),
}
