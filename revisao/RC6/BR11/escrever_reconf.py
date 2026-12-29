"""Grava SCRATCH/RC6/reconf_BR11.csv (os 5 do D-254 já gravados + os outros 36)."""
import csv
import os

S = os.environ["S"]
ant = list(csv.DictReader(open(S + r"\RC6\reconf_BR11.csv", encoding="utf-8")))
LOTE5 = ("a coleta deixou para o lote 5 (motivo confere: fora da ordem da D-254, que só pediu RC5-269, 270, 273 e 241; "
         "COMECE-AQUI seção 6); ")
NOVAS = [
    ("SC-016", "aberto", "Série C igual a dfd9b513 nos 12 jogos (só mudou a final de 1992, RC5-241): 1981 Izabelense 1-1 Santo Amaro-PE, 1992 Nacional-AM 2-2 Tuna Luso e Rio Branco-MG 0-1 Marília, 1994 Caldas 1-3 Vila Nova-GO; esperam jornal (D-13 C); D-13 aplicada: sim; no ar: sim"),
    ("CB-005", "aberto", "Copa do Brasil sem commit novo (e95594787, igual a dfd9b513): 1990 América-RN 1-0 Santa Cruz (27/06) e 1991 Vitória 0-0 Remo (25/04) esperam jornal (D-13 C); os outros 7 certos; D-13 aplicada: sim; no ar: sim"),
    ("SP-018", "aberto", "SP 1929 LAF igual a dfd9b513 (SP só mudou em 2008): Independência-SP 4º com 23 (ok); falta o Paulista 11º com 13 pts e 21 j (tabela publicada 12º, 11 pts, 20 j); no ar: sim"),
    ("SP-021", "aberto", "partidas do SP iguais a dfd9b513 (só 3 observações): 36 casos clube-dia com 2+ jogos, nenhum novo; falta 2ª fonte; no ar: não (o site não mostra a data)"),
    ("A2-024", "aberto", "A2 (bcd14e27b) só mudou 1986-0806 abd->awd: 1993 com 14 clubes em 3º; 2010 3º Guaratinguetá e 4º São Bernardo; 2012 3º Atlético Sorocaba e 4º Penapolense (pt ao contrário); a coleta deixou aberto; no ar: sim"),
    ("QC-012", "aberto", "Série C igual nos 16 jogos (1995 Itumbiara 0-0 Planaltina, 1998 Icasa 2-1 EC Limoeiro, 2003 Uberlândia 1-1 Francana, 2005 Operário-MS 1-3 Cianorte); falta 4ª fonte; no ar: sim"),
    ("RC4-011", "aberto", "igual: Série C 1987 Branco Mixto 0-0 Sobradinho em 1987-10-25 ('data a conferir'), Sobradinho com 2 jogos no dia; falta 2ª fonte; no ar: não (o site não mostra a data)"),
    ("BRASC1-010", "aberto", "SC só mudou em 1931, 2000 e 2008: 1925, 1926, 1928, 1934, 1943 e 1945 seguem com 0 jogos e a nota 'edição sem jogos em nenhuma fonte' (o FN tem jogos); D-60 aplicada: parcial; no ar: sim"),
    ("CL4-022", "aberto", "sistemático: no período só o 'Brasil' de SC 1931 passou do Blumenau para o Brasil de Tijucas (RC5-269); os ambíguos, o Independente-PR e o Guarani-SC seguem como em 26/12; no ar: sim"),
    ("BRARJ1-009", "aberto", "RJ (bcd14e27b) só mudou 1999-0048 abd->awd (forma): placares diferentes do FN como em 26/12 (111 reais); esperam jornal (D-13); D-13 aplicada: sim (mantém); no ar: sim"),
    ("BRAMG1-003", "aberto", "partidas de MG iguais a dfd9b513: 116 diferenças do FN como em 26/12; D-13 aplicada: sim (mantém); no ar: sim"),
    ("BRAL1-005", "aberto", "parcial: AL 1997 três jogos adiados foram para 14 e 21/05 (lote 1, BRRN1-008: saem ASA e Capela em 11/05 e Dínamo em 18/05 com 2 jogos no dia); casos clube-dia 30 -> 27 (minha contagem), nenhum novo; as datas só do Bola seguem (D-13); D-13 aplicada: sim; no ar: não (o site não mostra a data)"),
    ("BRPA1-008", "aberto", "PA 1917 e 1938 iguais (29 e 13 jogos; Tuna Luso 1-2 Nacional-PA 26/06/1938); falta 3ª fonte (D-13); no ar: sim"),
    ("BRAM1-005", "aberto", "AM 1979 igual (Nacional-AM 4-0 Sul América 20/06; 2-0 Fast 12/09; desempate 1-0 Rio Negro 23/09 no dia do Rio Negro 1-0 Nacional); falta 3ª fonte (D-13); no ar: sim"),
    ("RC5-014", "aberto", LOTE5 + "CE igual: 2004 3º Atlético Cearense 26 e Limoeiro 6º com 27 (a página: Limoeiro 3º); no ar: sim"),
    ("RC5-017", "aberto", "partidas de PE iguais a dfd9b513: 1924 (41 x 48), 1941 (35 x 42), 1946 (27 x 31) sem os W.O. por desistência que a página conta; D-60 aplicada: parcial; no ar: sim"),
    ("RC5-100", "aberto", "parcial: casos clube-dia (dfd9b513 -> atual, minha contagem): AL 30->27 (1997, lote 1), GO 10->8 (1964, datas desconhecidas), PA 13->3 (1970 e 2012), MT 16->16 (sai Barra do Garças 04/05/1997, entra Mixto 06/05/1997: BR11-N04), os outros iguais (BA 21, PE 18, PR 33, RS 37, SC 9, A2 16, Série C 3); falta 2ª fonte; no ar: não (o site não mostra a data)"),
    ("RC5-142", "aberto", "PR clubes.csv e partidas de 1980/1996 iguais a dfd9b513: 1980 33 jogos e 1996 9 do 'Toledo' (Toledo EC), 1996 24 do 'Maringá' (2014-2026); no ar: sim"),
    ("RC5-143", "aberto", "partidas do RS iguais a dfd9b513: 18 jogos do 1º Turno de 1979 em 1979-04-01, 15 clubes com 2 jogos no dia; no ar: não (o site não mostra a data)"),
    ("RC5-144", "aberto", "PR 1963 igual (Guarani de Bandeirantes 1-3 Cambará em 15/09 e de novo em 17/11; Cambará W-0 Santa Mariana fora): a regra '[unknown date(s)]' do lote 3 não pega o '[date unknowed]'; no ar: sim"),
    ("RC5-146", "aberto", "gols do SP iguais a dfd9b513: 2001, 2003 e 2004 com os dois colchetes na volta e 0 gols lidos; 2025 Portuguesa x Novorizontino sem gols; no ar: sim"),
    ("RC5-179", "aberto", "Série C 1987 Azul/Branco e 2000 iguais (classificação sem mudança): falta 'acesso' de quem subiu pelo regulamento; no ar: sim"),
    ("RC5-242", "aberto", LOTE5 + "Série D sem commit novo (e95594787): 2015 B4 como 'Primeira fase, Grupo A5' e B5 como 'Oitavas de final'; no ar: sim"),
    ("RC5-243", "aberto", LOTE5 + "Copa 1999: a nota de intervalo segue nos 56 jogos da 1ª fase; no ar: sim"),
    ("RC5-244", "aberto", LOTE5 + "Copa 1994: 3 quartas com o dia fora do intervalo da nota (04/06, 14/06, 19/06); D-245 aplicada: não; no ar: sim"),
    ("RC5-271", "aberto", LOTE5 + "todas as linhas com ajuste seguem com 'punição de pontos (Wikipédia)', também os bônus (SC 1991, PA 1981) e os da RSSSF; no ar: sim"),
    ("RC5-272", "aberto", LOTE5 + "AM 2020: 2ª fase, 3º lugar e final ainda em 2020-02-15..2020-03-01 (eram 2021); no ar: sim"),
    ("RC5-274", "aberto", LOTE5 + "PE 2000: Ferroviário Serra Talhada 0-3 Santa Cruz em 22/04 e 0-2 em 29/04; o 0-3 Vitória das Tabocas segue fora; no ar: sim"),
    ("RC5-275", "aberto", LOTE5 + "partidas do SP iguais: os 16 jogos (9 de 1995 com 'adiado para') sem as datas do FN; no ar: não (o site não mostra a data)"),
    ("RC5-276", "aberto", LOTE5 + "RJ 1998 Vasco 1-0 Bangu em 01/04 (obs 'Jan 18') e Vasco 5-0 Americano em 18/03 (obs 'Feb 1') iguais; no ar: não (o site não mostra a data)"),
    ("RC5-277", "aberto", LOTE5 + "RS 1995: Fase final Ypiranga-RS 1-0 Internacional em 1995-04-15 e o 1-0 da Primeira fase em 1995-04-12, iguais; no ar: não (o site não mostra a data)"),
    ("RC5-278", "aberto", LOTE5 + "BA 1999 semifinais de volta Bahia 1-1 Camaçari e Vitória 1-0 Poções em 1999-03-15 (antes da ida, 09/05); 1997 igual; no ar: não (o site não mostra a data)"),
    ("RC5-279", "aberto", LOTE5 + "AL 2004 ida e volta da final em 09/05; 2008 2º turno semifinal como antes; 1927 CRB e Tiradentes W.O. Flamengo-AL em 11/09 (dia do CRB 6-0 Barroso); no ar: não (o site não mostra a data)"),
    ("RC5-280", "aberto", LOTE5 + "MG 1933 América-MG 4-1 Retiro segue em 1933-12-10 (página '[1934, Jan 21]'); no ar: não (o site não mostra a data)"),
    ("RC5-281", "aberto", LOTE5 + "SC 2016 só o Camboriú rebaixado; Guarani-SC sem marca; Avaí 10º; no ar: sim"),
    ("RC5-282", "aberto", LOTE5 + "RJ 2015 Boavista 5º e Nova Iguaçu 6º 'rebaixado' à frente de 6 clubes; no ar: sim"),
]
ordem = [r["id"] for r in csv.DictReader(open(S + r"\RC6\abertos_BR11.csv", encoding="utf-8"))]
tudo = {r["id"]: (r["id"], r["situacao_nova"], r["nota"]) for r in ant}
for x in NOVAS:
    tudo[x[0]] = x
assert set(tudo) == set(ordem), (set(ordem) - set(tudo), set(tudo) - set(ordem))
with open(S + r"\RC6\reconf_BR11.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    for i in ordem:
        w.writerow(tudo[i])
print(len(ordem))
