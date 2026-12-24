"""RC6 / CC8: grava SCRATCH/RC6/reconf_CC8.csv e SCRATCH/RC6/novos_CC8.csv (cub-1 e lca-1; reconferência de 24/12/2026)."""
import csv

SCRATCH = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad"
R = "banco/site: falta recarga"

RECONF = [
    ("CUB1-001", "corrigido", f"1980: 8º Guantánamo e 9º Santiago de Cuba (12 pts, fonte RSSSF cuba80), 10º Holguín a 14º Granma, ordem da página; leitura de '=8.' em coleta/cub-1/ler_rsssf.py; {R}"),
    ("CUB1-002", "corrigido", f"16 marcas: 1980 os 6 de baixo (Santiago 9º a Granma 14º, nota D-113); 1982 Matanzas (perdeu o playoff) além do Ciego; 2009/10 os 8 'Ascenso' + Santiago de Cuba (repescagem), Cienfuegos com a nota de que voltou pela repescagem; D-113 aplicada: sim; {R}"),
    ("CUB1-003", "corrigido", f"2025: 3º Guantánamo, 4º Villa Clara, 5º Cienfuegos, 6º Las Tunas, 7º Ciego de Ávila, 8º Artemisa (perdedores do Play-In); 2022 e 2023 iguais ao de 16/12; {R}"),
    ("CUB1-004", "corrigido", f"2002/03: 3º Cienfuegos (51 pts) e 4º Pinar del Río (53), com a nota 'Cienfuegos finished third...'; {R}"),
    ("CUB1-005", "corrigido", f"soma das tabelas publicadas + mata-mata, ajuste = pênaltis: 2000/01 La Habana 36 j 76 pts, 11º Granma 19, 12º Guantánamo 11, 13º Las Tunas 10, 14º Matanzas e 15º Isla 7, 16º Provincia 4; 1999/00 Cienfuegos 10º 19; 2001/02 Holguín 6º 49; 2003: 2ª fase + fase final (a 1ª fase fica fora dos números, a página só tem parte dela; escrito na fonte), 6 eliminados só com os pontos do grupo; {R}"),
    ("CUB1-006", "corrigido", f"2003-11-29 Ciego de Ávila 3-0 Santiago de Cuba normal e Matanzas 0-3 Cienfuegos awd; 2003-10-08 La Habana 0-3 Camagüey awd; notas vizinhas limpas (Pinar 1-1 Ciego, 18/10); 2004-09-01 Sancti Spíritus 1-1 Santiago normal, 1-2 de 04/09 sem 'jogo repetido', Ciego x Las Tunas 'awarded 0-3...; abandoned at 0-2 in 80''; {R}"),
    ("CUB1-007", "corrigido", f"W.O. com o vencedor na observação: 1980 Guantánamo x Santiago; 2001/02 Holguín, Sancti Spíritus (12/09), Cienfuegos (2 jogos), Industriales (13/03/2002, era n/p); 2003 os 2 jogos 0-3 awd (CUB1-006); {R}"),
    ("CUB1-008", "corrigido", f"pontos_vitoria = 3 em 1997 e 1998; 1998 ajuste 0 nos 6 (Villa Clara 36); {R}"),
    ("CUB1-009", "corrigido", f"grupos nos jogos: 1999/00 a 2004/05 (A-D; jogos entre grupos sem grupo e com 'jogo interzonal'), 2013, 2017, 2018 (A-C), 2019 (Ocidental/Oriental), 2022, 2023 (A-B), 2025 (A-D); 2007/08 a 2009/10 sem grupo nos jogos com prova: os 120 pares jogam 2 vezes (240 jogos, 30 por clube), grupo só na tabela; {R}"),
    ("CUB1-010", "corrigido", f"1998 'Hexagonal final' (liga) + Final; 1999/00 e 2000/01 'Disputa do 3º lugar' à parte; 2013 'Primeira fase' (grupos) e 'Segunda fase'; 2025 Repescagem (ordem 2) antes da Final do Apertura e do Clausura; {R}"),
    ("CUB1-011", "corrigido", f"vices: 1931 e 1933 Real Iberia, 1941 CD Centro Gallego, 1948 Deportivo España (Cuba) (novo), 1949 Juventud Social Ceiba (novo), com a fonte da página; 1912 e 1925 sem vice (só a Wikipédia es, como a sugestão manda); {R}"),
    ("CUB1-012", "corrigido", f"3º da coluna Third em 1978/79 a 1996 (17 edições sem tabela) sem números; 1997 as 6 linhas só com pontos (3º La Habana 23, 4º Santiago 23, 5º Holguín 9, 6º Camagüey 5); 1956 Deportivo Minas e Juventud Católica de Placetas em 3º (D-02); {R}"),
    ("CUB1-013", "aberto", "feito: as 7 linhas da contagem saíram e entraram as 10 temporadas com 2 fontes (11 linhas; 2006 Zuaznabar 15, 2009/10 Sander Fernández 29...); falta a parte da cubatops, que a coleta não baixou: baixei (data/cache/revisao/RC6/CC8/cubatops.html) e ela confere com a Wikipédia es em 2005/06 Tielves 11, 2008/09 Celada e Montero 16, 2012 Linares 12, 2013 Márquez 16, 2015 Sander 15, 2016 Sander 16, 1975-1977 Núñez 9/11/13, 1979 os 4 com 7 (Azcuy, Delgado, Pereira, Núñez), 1981 Agustín Pérez 8, 1983 Frank Pérez 9, 1984 Roldán 14, 1985 Pereira 19, 1986 Osvaldo Alonso 19, 1987 Matos 14, 1992 Betancourt 8, 1993 Piedra 5, 1994 R. García 7, 1995 R. García 4, 1996 Osmín Hernández 7, 1997 Osmín 5, 1998 Betancourt 14, 1941 Tuñas 28, 1944 Vinyets 12 (2007/08 fica fora: cubatops e es 21, cuba08 e en 22); D-75 aplicada: parcial; no ar: não"),
    ("CUB1-014", "corrigido", f"'Habana (seleção provincial)' em 1965 a 1970/71 (campeão 1965-1967, vice 1969 e 1970/71); La Habana FC só 1916; D-109 aplicada: sim; {R}"),
    ("CUB1-015", "corrigido", f"'Azucareros (2004)' só em 2004/05; 'Azucareros (Cuba)' de 1966 a 1976 (títulos 1974 e 1976); D-110 aplicada: sim; {R}"),
    ("CUB1-016", "corrigido", f"'Industriales' 1963-1973 (títulos 1963, 1964, 1972, 1973); 'Industriales (1999)' de 1999/00 a 2009/10; D-111 aplicada: sim; {R}"),
    ("CUB1-017", "corrigido", f"campeões da lista mantidos e observação com a nota [Pra 13] / 'championship leader' em 1913, 1914, 1916, 1918 e 1930; D-112 aplicada: sim; {R}"),
    ("CUB1-018", "corrigido", f"1912 com os 5 jogos da cuba12 (3 'bt/lt', o 'unk' fora) e observação certa, Euskeria SC novo; 1948 com a tabela final de 6 (Juventud Asturiana e España 28, Real Iberia 22...) e a nota do desempate; 1934 com a nota da tabela parcial; {R}"),
    ("CUB1-019", "corrigido", f"o 'Grupo C vs Grupo D' saiu do gol e do gols_texto (7 jogos de 1999/00); Pinar del Río 0-1 Matanzas de 30/09/1999 sem autor; {R}"),
    ("CUB1-020", "corrigido", f"observação de 2000/01 a 2002/03 cita cuba01/cuba02/cuba03; a ficha (coleta/comum-concacaf/documentacao/cub-1.md) já diz 'mais jogos que o esperado: 2008/09 (257 de 256)...' e 'No banco: sim; último commit do pacote: 56be6d25' (o recado diz 'não feito', mas está feito); {R}"),
    ("LCA1-001", "aberto", "2010 feito: 5º Rovers United 9, 6º Challengers 7, 7º Roots Alley Ballers 3 e 8º GSYO 1 (tabela de 23/08, 'tabela parcial'), Roots e GSYO rebaixados; falta 2016: Ciceron Seagulls e Rovers United só na observação da edição, sem linha nem marca (classificacao_final.posicao é NOT NULL; espera o agente 1 aceitar rebaixado sem posição); D-134 aplicada: parcial; no ar: não"),
    ("LCA1-002", "corrigido", f"artilheiros.csv: 2021 Sherwin Simon, Northern United (Santa Lúcia), 7, fonte RSSSF + Wikipédia en; 2018 fora com a divergência (6 e 6 x 7 e 6) na observação; {R}"),
    ("LCA1-003", "corrigido", f"o Teran John de 2017 saiu (contagem só em edição completa); {R}"),
    ("LCA1-004", "corrigido", f"'Orion (Santa Lúcia)' em clubes.csv e nos jogos de 2000, 2001 e 2003/04; {R}"),
    ("LCA1-005", "corrigido", f"2003/04: saíram as cópias do '[Dec ?]' (stlucia03:74 Orion 3-0 Pakis e :75 Northern United 4-0 Nyabinghi); 26 -> 24 jogos; o VSADC 1-1 Pioneers sem data com 'pode ser repetição...'; {R}"),
    ("LCA1-006", "corrigido", f"os dois Platinum separados, com a divergência das fontes na nova coluna observacao do clubes.csv (o futebol/carregar_pacotes.py lê a coluna); D-133 aplicada: sim; {R}"),
    ("LCA1-007", "aberto", "os 8 jogos bt/lt (2000: 3; 2003/04: 2; 2011: 3) seguem resultado_especial 'wo', todos com a observação 'vitória do X sem placar conhecido (a página diz só quem venceu)'; falta o código próprio de 'vitória sem placar' (agente 1); no ar: não"),
    ("LCA1-008", "corrigido", f"2016-11-13 Platinum FC x Ciceron Seagulls: wo, 'W.O.: vitória do Platinum FC ...; Ciceron dns' (era n/p); {R}"),
    ("LCA1-009", "corrigido", f"2000 e 2005/06: 'empate com gols vale 2 pontos e 0-0 vale 1 (o ajuste é a diferença para 3-1-0)'; 2003/04 sem '(a classificação é a tabela publicada)'; 1999 com 'it is assumed score draws gave 2 points to both teams'; {R}"),
    ("LCA1-010", "corrigido", f"rodada vazia nos 7 jogos de 2011 (11/09 a 25/09) e nos 6 de 2016 ('[Nov ?]' a 14/12); a rodada 1 de 2016 e as outras edições iguais; {R}"),
    ("LCA1-011", "corrigido", f"2011 rodada 4: 09/07 Northern United x Pakis e VSADC x Challengers, 10/07 Big Players x Square United e Lancers x Rovers United, com a nota da Wikipédia en; {R}"),
    ("LCA1-012", "corrigido", f"2016: os dois jogos de 14/12 com a data da RSSSF e a divergência da Wikipédia en (08/12) na observação; {R}"),
    ("LCA1-013", "corrigido", f"2017: Ti Rocher e VSADC os dois em 3º com a nota; Young Roots 7º sem marca e com 'abaixo da linha de corte... a página não diz Relegated'; {R}"),
    ("LCA1-014", "corrigido", f"2002: Northern United 3-1 Challengers na 'Primeira fase', grupo B; fases.csv 'grupos', 2; {R}"),
    ("LCA1-015", "corrigido", f"cidades: 1987 All Starz e Allez (Anse La Raye), B1 FC (Marchand), T-Valley FC (Bois Dinde Jacmel), Fire Strikers (Desruisseaux), GMC United (Gros Islet), Knights SC e Victory Eagles SC (Vieux Fort); El Niños, Juventus e Ti Rocher vazias; {R}"),
]

COLS = ["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade", "quem_corrige", "situacao"]
NOVOS = [
    ["CC8-N01", "cub-1", "C datas (intervalo, 56be6d25)", "2001/02; 2003", "Sancti Spíritus; Guantánamo; Isla de la Juventud; Villa Clara; Santiago de Cuba; Industriales (1999); Provincia de La Habana; Matanzas; Pinar del Río; Cienfuegos; Las Tunas; Holguín",
     "pacote: 7 jogos 'bt/lt' de rodada com intervalo ficaram sem data e SEM 'data entre' na observação (só 'vitória do X sem placar conhecido'): 2001/02 Round 9 [Sep 29,30] Sancti Spíritus x Guantánamo e Isla de la Juventud x Villa Clara (cuba02:135-136); 2003 Round 11 [Sep 6,7] Santiago de Cuba x Sancti Spíritus, Industriales (1999) x Provincia de La Habana, Matanzas x Pinar del Río, Cienfuegos x Isla de la Juventud, Las Tunas x Holguín (cuba03a:117-122). Em 16/12 tinham 2001-09-29 e 2003-09-06; os outros jogos das mesmas rodadas têm 'data entre ...'",
     "Regressão de 56be6d25: o código comum (coleta/comum-concacaf/rsssf_concacaf.py, bloco do intervalo: 'if txt and j[\"nota\"].strip() not in (\"bt\", \"lt\")') não põe o intervalo quando a nota é só 'bt'/'lt'; a decisão do Guilherme de 23/12 manda tirar a data e escrever o intervalo na observação | SUGESTÃO: 'data entre 29/09/2001 e 30/09/2001 (a página dá só o intervalo)' nos 2 de 2001/02 e 'data entre 06/09/2003 e 07/09/2003 ...' nos 5 de 2003; fonte: https://www.rsssf.org/tablesc/cuba02.html ; https://www.rsssf.org/tablesc/cuba03a.html ; mexer em: coleta/comum-concacaf/rsssf_concacaf.py (juntar 'bt; data entre ...') e coleta/cub-1/importar.py (hoje testa x.nota in ('bt','lt'), l.452/468/720: aceitar 'bt; ...' como a lca-1); conferir as outras ligas com bt/lt (vin-1, atg-1, sur-1...)",
     "https://www.rsssf.org/tablesc/cuba02.html ; https://www.rsssf.org/tablesc/cuba03a.html", "baixa", "coleta-concacaf", "aberto"],
    ["CC8-N02", "lca-1", "C datas (intervalo, 56be6d25)", "2003/04", "GSYO; VSADC",
     "pacote: GSYO x VSADC ('[Nov 15,16]', stlucia03:38) sem data e sem 'data entre' na observação (só 'vitória do GSYO sem placar conhecido (a página diz só quem venceu)'); em 16/12 tinha 2003-11-15. O recado de 23/12 diz que o jogo voltou 'com a nota do intervalo', mas a nota não está no pacote",
     "Mesma causa do CC8-N01: o rsssf_concacaf.py não junta o intervalo à nota 'bt'; o _so_vencedor/_nota_jogo do coleta/lca-1/importar.py já aceita 'bt; data entre ...', mas a nota chega só 'bt' | SUGESTÃO: 'data entre 15/11/2003 e 16/11/2003 (a página dá só o intervalo)' na observação; fonte: https://www.rsssf.org/tabless/stlucia03.html ; mexer em: coleta/comum-concacaf/rsssf_concacaf.py (bloco do intervalo, exceção do 'bt'/'lt')",
     "https://www.rsssf.org/tabless/stlucia03.html", "baixa", "coleta-concacaf", "aberto"],
]


def main():
    ids = [r["id"] for r in csv.DictReader(open(f"{SCRATCH}\\RC6\\abertos_CC8.csv", encoding="utf-8"))]
    assert ids == [r[0] for r in RECONF], (set(ids) ^ {r[0] for r in RECONF})
    with open(f"{SCRATCH}\\RC6\\reconf_CC8.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["id", "situacao_nova", "nota"]); w.writerows(RECONF)
    with open(f"{SCRATCH}\\RC6\\novos_CC8.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(COLS); w.writerows(NOVOS)
    print(len(RECONF), "reconf;", len(NOVOS), "novos")


if __name__ == "__main__":
    main()
