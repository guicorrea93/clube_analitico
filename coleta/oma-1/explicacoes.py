"""Correções e casos especiais da liga omanita, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo que a fonte dos jogos não marca: chave (temporada, mandante, visitante) -> {"gm",
  "gv" (o placar dado), "campo" (o de campo, quando a fonte tem outro), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência.
- MATRIZ_CORRIGE: placares da matriz de resultados da Wikipédia (2010/11, a única fonte dos jogos) corrigidos por outra
  fonte, quando a tabela da RSSSF só fecha com eles: chave (temporada, mandante, visitante) -> {"gm", "gv", "motivo"}.
- EXTRAS: jogos que a página não deixa ler (o desempate do título de 1994/95, com o placar do intervalo no meio e os
  autores em colunas; a decisão de 1975/76, só numa nota da lista de campeões): temporada -> [jogos].
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
- REBAIXADOS e NAO_REBAIXADO: a marca de rebaixado que a tabela não dá (as linhas "Relegated: ..." e "NB: X relegated"
  depois da tabela e da repescagem) ou dá a mais (a ampliação da liga), com a prova; OBS_LINHA: a nota da linha sem
  mudar a situação (2º parecer da revisão, 30/12/2026, OMA1-001 e OMA1-002).
- GRAFIAS: grafias do mesmo jogador na mesma página da RSSSF (mesmo clube e temporada), juntadas antes de gravar os gols
  (OMA1-004).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2015/16", 1): ("\nRoud 4", "\nRound 4", "o título da 4ª rodada escrito \"Roud 4\" (os 7 jogos ficavam sem a rodada)"),
    ("1998/99", 1): ("Yasser Saeed 90,Mustaph Al-Haddaoui 5", "Yasser Saeed 90; Mustaph Al-Haddaoui 5",
                     "Fanja 2-2 Al-Suwaiq (5ª rodada): falta o \";\" entre os lados (Yasser Saeed é do Fanja: o gol dele "
                     "na 2ª rodada, Fanja 1-2 Zofar; 2 autores de cada lado)"),
    ("1998/99", 2): ("Khaled Jassem 53,Jassem Ibrahim 66", "Khaled Jassem 53; Jassem Ibrahim 66",
                     "Al-Suwaiq 3-1 Sohar (12ª rodada): falta o \";\" antes do autor do Sohar (Jassem Ibrahim marcou pelo "
                     "Sohar na 1ª e na 11ª rodadas)"),
    ("1998/99", 3): ("[Shoaib Mohamed 68, Dawood Suleyman 69; Tareq Thani 8, Akbar Eid 30, Sharafeddine Ramadan 52]",
                     "[Tareq Thani 8, Akbar Eid 30, Sharafeddine Ramadan 52; Shoaib Mohamed 68, Dawood Suleyman 69]",
                     "Ittihad 3-2 Sohar (8ª rodada): os lados dos autores vêm trocados (2 antes do \";\" e 3 depois; Dawood "
                     "Suleyman é do Sohar: os gols dele na 1ª, 3ª e 5ª rodadas)"),
    ("1999/00", 1): ("Fouad Samhan (26']", "Fouad Samhan (26')]",
                     "Oruba 4-2 Sohar (9ª rodada): falta o \")\" do minuto do último autor"),
}
OGOL_CORRIGE: dict = {
    ("2019/20", "Al-Ahli Muscat"): {
        "clube": "Muscat",
        "motivo": "o ogol chama o Muscat Club de \"Al-Ahli Muscat\" em 2019/20 (os 26 jogos do Muscat da RSSSF, com o mesmo "
                  "adversário e a mesma data: \"Muscat 1-3 Saham\" na 1ª rodada, em 15/09/2019); o Ahli Sidab não jogou a "
                  "1ª divisão em 2019/20"},
    **{(tp, "Al-Shabab Seeb"): {
        "clube": "Al-Seeb",
        "motivo": f"em {tp} o ogol põe o Al-Seeb com o nome e o id do Al-Shabab (\"Al-Shabab Seeb\", 56419): o Al-Shabab não "
                  "jogou a 1ª divisão nesse ano (a tabela da RSSSF tem o Seeb e não o Al-Shabab) e os 26 jogos do "
                  "\"Al-Shabab Seeb\" são os do Seeb na RSSSF (mesmos adversários, datas e placares)"}
       for tp in ("2019/20", "2021/22", "2022/23")},
}
AWD: dict = {}
JOGO_CORRIGE: dict = {
    ("2025/26", "2026-05-23", "Ibri", "Al-Seeb"): {
        "mandante": "Al-Seeb", "visitante": "Ibri", "gm": 7, "gv": 1,
        "motivo": "o ogol dá \"Ibri Club 7-1 Al-Seeb\" na 26ª rodada; o Sportytrader dá \"Al-Seeb vs Ibri\", 7-1, em 23/05/2026 "
                  "(o turno em Ibri foi o 1-0 do Ibri em 07/02/2026), e a tabela da RSSSF (Al-Seeb 59-14 e uma derrota; "
                  "Ibri 27-52) só fecha com a vitória do Al-Seeb por 7-1: mando e placar invertidos no ogol"},
    ("2025/26", "2025-09-20", "Al-Rustaq", "Bahla"): {
        "gm": 0, "gv": 1, "data": "2025-09-25",
        "motivo": "o ogol dá Al-Rustaq 0-0 Bahla em 20/09/2025; o Sportradar (statshub, 3ª rodada) e o Planet Sport dão "
                  "Al-Rustaq 0-1 Bahla em 25/09/2025 (0-1 no intervalo), e a tabela da RSSSF (Bahla 12-4-10 39-32, Al-Rustaq "
                  "3-6-17 24-46) só fecha com a vitória do Bahla"},
    ("2025/26", "2026-05-23", "Sohar", "Sur"): {
        "mandante": "Sur", "visitante": "Sohar",
        "motivo": "o ogol dá Sohar 3-3 Sur na 26ª rodada, com o mesmo mando do 1-1 da 13ª (08/02/2026); o transfermarkt "
                  "(calendário OM1L, 26ª rodada) e o Soccerway dão Sur 3-3 Sohar em 23/05/2026: mando trocado no ogol "
                  "(a tabela não muda)"},
}
MATRIZ_CORRIGE: dict = {
    ("2010/11", "Al-Oruba de Sur", "Al-Tali'aa"): {
        "gm": 0, "gv": 1,
        "motivo": "a matriz da Wikipédia dá 3-2; o Soccerway dá Al-Oruba 0-1 Al-Tali'aa em 03/01/2011 (8ª rodada), e só com "
                  "ele a tabela da RSSSF fecha (Al-Oruba 12-4-6 31-14, Al-Tali'aa 6-8-8 27-27)"},
    ("2010/11", "Al-Oruba de Sur", "Ahli Sidab"): {
        "gm": 0, "gv": 1,
        "motivo": "a matriz da Wikipédia dá 2-1; o Soccerway dá Al-Oruba 0-1 Ahli Sidab em 11/02/2011 (13ª rodada), e só com "
                  "ele a tabela da RSSSF fecha (Al-Oruba 12-4-6 31-14, Ahli Sidab 7-5-10 14-23)"},
}
AWD_SEM_GOLS: set = set()
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA: dict = {}
EXTRAS: dict = {
    "1975/76": [{"mandante": "Fanja", "visitante": "Rowi", "gm": 4, "gv": 0, "fase": "Final", "fonte": "RSSSF",
                 "fonte_id": "omanchamp",
                 "motivo": "a decisão do título, da nota da lista de campeões da RSSSF (\"Fanja defeated Rowi 4-0 to claim "
                           "the title\"), sem a data; o mando não é conhecido (fica a ordem da nota)"}],
    "1994/95": [{"mandante": "Sur", "visitante": "Al Seib", "gm": 2, "gv": 1, "fase": "Desempate do título",
                 "fonte": "RSSSF", "fonte_id": "oman95", "data_ogol": "F", "publico": 15000,
                 "gols": [(0, "Mohamed Khamis", 82, "normal"), (0, "Yousef Saleh", 87, "normal"),
                          (1, "Hammoud Khalfan", 90, "normal")],
                 "motivo": "desempate do título entre os dois primeiros, empatados com 58 pontos (RSSSF: \"Championship "
                           "Playoff: Sur 2-1 (0-0) Al Seib [Att: 15,000]\", com os autores em colunas; a data é a do ogol, "
                           "que tem o mesmo jogo e o mesmo placar)"}],
}
TABELA_RSSSF: dict = {
    "1996/97": "a RSSSF avisa que o saldo de gols da tabela está errado (\"Note: goal difference incorrect\": 317 gols pró e "
               "310 contra); sem outra fonte, ficam os números dela; os 24 jogos das 4 rodadas não bastam para conferir",
    "1997/98": "a linha do Al-Oruba na RSSSF (16 jogos, 9-6-3, 25-20, 27 pontos) não fecha (9-6-3 são 18 jogos e 33 "
               "pontos); a Wikipédia dá 9-6-1; 6-9-1 fecharia os 16 jogos e os 27 pontos (a ordem da tabela, 3º atrás do "
               "Sur com 28), mas a tabela inteira também não fecha (59 a 62 vitórias para 56 a 58 derrotas, 249 gols pró "
               "e 247 contra): ficam os números da RSSSF, sem o ajuste de pontos (SEM_AJUSTE)",
    "1999/00": "a 14ª rodada é \"[Mar 10-13]\" e a 10ª \"[Jan 27,28]\": os jogos delas ficam sem data, com o intervalo "
               "na observação (D-228); o Al-Nasr 3-1 Sohar da 10ª rodada, adiado, tem a data dele (10/03/2000)",
    "2010/11": "os jogos são os da matriz de resultados da Wikipédia, com dois placares corrigidos pelo Soccerway "
               "(Al-Oruba 0-1 Al-Tali'aa e Al-Oruba 0-1 Ahli Sidab; MATRIZ_CORRIGE): com eles a tabela da RSSSF fecha nos "
               "12 clubes; o Soccerway dá outros 4 placares diferentes da matriz (Ahli Sidab 0-1 Oman Club, Al-Shabab 0-2 "
               "Saham, Salalah 1-2 Al-Nasr, Saham 3-0 Oman Club), mas com eles a tabela deixa de fechar: fica a matriz; a "
               "tabela da Wikipédia dá ao Al-Nasr 5-7-10 (a RSSSF, 4-7-11, que fecha com os 19 pontos e com os jogos)",
    "2018/19": "o calendário do ogol tem só 90 dos 182 jogos e 51 placares diferentes dos da RSSSF (16 invertidos); a "
               "RSSSF fecha a tabela final com os seus jogos: fica ela",
    "2025/26": "os jogos são os do ogol (a RSSSF só tem a tabela; a Wikipédia não tem o artigo), com 2 placares "
               "corrigidos (JOGO_CORRIGE), 5 mandos virados porque fecham a tabela da RSSSF e o mando do Sur 3-3 Sohar da "
               "26ª rodada; o transfermarkt (os 182 jogos) e o Soccerway (106 jogos, rodadas 13 a 26) dão os mesmos pares "
               "e placares em todos os jogos, também nos corrigidos e nos virados",
}
# linhas da tabela da RSSSF sem o ajuste de pontos (os números não fecham por erro da fonte, não por punição)
SEM_AJUSTE: set = {("1997/98", "Al-Oruba de Sur")}

# rebaixados que a linha da tabela da RSSSF não marca, com a prova (OMA1-001): (temporada, clube) -> nota. Todos fora
# da 1ª divisão da temporada seguinte do pacote
REBAIXADOS: dict = {
    ("2000/01", "Muscat"): "RSSSF (oman01): \"Relegated: Rowi and Boshar\" depois da tabela (o Rowi, hoje Muscat), com a "
                           "linha de corte abaixo do 8º",
    ("2000/01", "Bosher"): "RSSSF (oman01): \"Relegated: Rowi and Boshar\" depois da tabela, com a linha de corte abaixo "
                           "do 8º",
    ("2007/08", "Al-Wahda de Sur"): "perdeu a repescagem contra o Sohar (2ª divisão; RSSSF oman08: \"NB: Al-Wahda lost "
                                    "promotion/relegation playoff against Sohar\"); a repescagem fica fora da tabela",
    ("2010/11", "Muscat"): "perdeu a repescagem contra o Fanja (2ª divisão; RSSSF oman2011: \"Fanja 0-1 Muscat / Muscat "
                           "1-2 Fanja [aet] NB: Muscat relegated\"); a repescagem fica fora da tabela",
    ("2012/13", "Al-Tali'aa"): "perdeu a repescagem contra o Sohar (2ª divisão; RSSSF oman2013: \"Sohar 0-0 Talee'a / "
                               "Talee'a 1-1 Sohar NB: Sohar promoted on away goal\"); a repescagem fica fora da tabela",
    ("2015/16", "Al-Musannah"): "perdeu a repescagem contra o Ja'lan (2ª divisão; RSSSF oman2016: \"Jalan 2-1 Masnaah NB: "
                                "Jalan promoted, Masnaah relegated\"); a repescagem fica fora da tabela",
    ("2016/17", "Al-Khaburah"): "perdeu a repescagem contra o Mirbat (2ª divisão; RSSSF oman2017: \"Khabourah 1-1 Mirbat "
                                "NB: Mirbat promoted, Al-Khabourah relegated\"); a repescagem fica fora da tabela",
}
# marcados "Relegated" na tabela da RSSSF que ficaram na 1ª divisão (OMA1-002): (temporada, clube) -> nota
NAO_REBAIXADO: dict = {
    ("2011/12", "Al-Musannah"): "terminou na zona de rebaixamento e ficou pela ampliação da liga a 14 clubes (RSSSF "
                                "oman2012: \"afterwards it was decided to extend the top level to 14 clubs; due to this, "
                                "Salalah and Al-Masnaa regained their place at the top level\"); jogou a 1ª divisão de "
                                "2012/13",
}
# D-319 (02/01/2027): quem caiu em campo (abaixo da linha de corte da tabela da RSSSF) e ficou na 1ª divisão pela
# desistência ou exclusão de outro fica COM a marca de rebaixado e a nota: (temporada, clube) -> nota
REBAIXADO_FICOU: dict = {
    ("2019/20", "Oman Club"): "caiu no campo (12º, abaixo da linha de corte da tabela da RSSSF oman2020) e ficou na 1ª "
                              "divisão em 2020/21 pela desistência do Fanja (\"Oman remained at first level following "
                              "withdrawal Fanja for financial reasons\") (D-319)",
    ("2023/24", "Bahla"): "caiu no campo (11º, abaixo da linha de corte da tabela da RSSSF oman2024) e ficou na 1ª divisão "
                          "em 2024/25 pela exclusão do Dhofar (\"Dhofar were relegated because of failing to obtain the "
                          "necessary local and Asian licenses; because of that, Bahla were reprieved from relegation\"; "
                          "oman2025: \"Bahla were readmitted on Sep 8\") (D-319)",
}
# a nota da linha, no lugar da que o código dá, sem mudar a situação: (temporada, clube) -> nota
OBS_LINHA: dict = {
    ("2011/12", "Salalah"): "perdeu a repescagem contra o Al-Seeb (RSSSF oman2012: \"Salalah 2-3 Seeb NB: Salalah "
                            "relegated\"), mas ficou pela ampliação da liga a 14 clubes (\"Salalah and Al-Masnaa regained "
                            "their place at the top level\"); jogou a 1ª divisão de 2012/13",
}
# grafias do mesmo jogador na mesma página da RSSSF (OMA1-004; revisao/OMA1/variantes_nomes.txt): (temporada, clube,
# grafia) -> nome que fica (o mais usado na página). Só os pares que diferem por letra trocada, dobrada ou a menos, ou
# pela transliteração do mesmo nome; ficam separados os de prenome diferente (2004/05 Al-Oruba de Sur: Massoud e Saoud
# Suwayyed; 1999/00 Al-Seeb: Hmoud e Mahmoud Khalfan) e o de nome a mais (2004/05 Muscat: Mohamed Taqi e Mohamed Ahmed
# Taqi), sem prova de que são o mesmo
GRAFIAS: dict = {
    ("1998/99", "Al-Ittihad de Salalah", "Majdi Sha'ban"): "Majdi Sha'aban",
    ("1998/99", "Al-Seeb", "Younes al-Fahdi"): "Younes Al-Fahidi",
    ("1998/99", "Sohar", "Dawood Sleyman"): "Dawood Suleyman",
    ("1998/99", "Sohar", "Dawood Soleyman"): "Dawood Suleyman",
    ("1999/00", "Al-Nasr de Salalah", "Aabdulghani Bouamira"): "Abdulghani Abou-Amira",
    ("1999/00", "Al-Nasr de Salalah", "Hassan Mostaheel"): "Hassan Mostahil",
    ("1999/00", "Al-Oruba de Sur", "Ya'aqoub Juma'a"): "Yaakoub Juma'a",
    ("1999/00", "Al-Seeb", "Hmood Khlfan"): "Hmoud Khalfan",
    ("1999/00", "Al-Seeb", "Moussa N'gay"): "Moussa N'Gay",
    ("1999/00", "Al-Suwaiq", "Abdulrsazzaq Khairi"): "Abdulrazzaq Khairi",
    ("1999/00", "Fanja", "Hamdan Hmoud"): "Hamdan Hmood",
    ("1999/00", "Muscat", "JJaber Al-Mas"): "Jaber El-Mas",
    ("1999/00", "Muscat", "Zafer Dahi"): "Zafer Al-Dahi",
    ("2001/02", "Dhofar", "Ahmed Farroq"): "Ahmed Farooq",
    ("2003/04", "Al-Nasr de Salalah", "Majdi Shabaa"): "Majdi Shaban",
    ("2004/05", "Al-Ittihad de Salalah", "Mahfouz Ramez"): "Mahfouz Rames",
    ("2004/05", "Al-Nasr de Salalah", "Majdi Shaabane"): "Majdi Shaaban",
}
