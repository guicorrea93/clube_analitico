"""RC6 / CC7: grava SCRATCH/RC6/reconf_CC7.csv e novos_CC7.csv (dom-1, guy-1, pur-1; reconferência de 24/12/2026)."""
import csv

S = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6"
R = "banco/site: falta recarga"
REC = {
 "DOM1-001": ("corrigido", f"D-81 aplicada: sim. Dois cadastros: Don Bosco Jarabacoa (2005-2014: campeão 2005, 4º 2007, 3º 2010, vice 2012/13 e 2014; nomes rsssf:Jarabacoa 2005-2014 e rsssf:Don Bosco 2009) e Jarabacoa FC (só 2018-2025/26, sem título nem vice; ogol só 'Jarabacoa  FC' 2018-2022). {R}"),
 "DOM1-002": ("corrigido", f"2019 pela D-02: 3 Atlético San Cristóbal 31, 4 Jarabacoa FC 35, 5 Vega Real 33, 6 Moca 30, 7 Atlántico, 8 O&M, 9 Delfines, 10 San Francisco, 11 Barcelona (NIVEL_FASE com Semifinal/Final do Apertura/Clausura). {R}"),
 "DOM1-003": ("corrigido", f"2019 Moca FC 7-10-5, 30 pts, ajuste -1, observação '1 ponto a menos por incidentes na semifinal do Apertura' (RSSSF); a ficha lista '2019: Moca FC -1'. {R}"),
 "DOM1-004": ("corrigido", f"2025/26 Atlético San Cristóbal 10º com situação 'rebaixado' e a observação 'excluído pela FIFA (manipulação de resultados) e rebaixado à LDF Expansión' (RSSSF domrep2025/2027, Wikipédia en). {R}"),
 "DOM1-005": ("corrigido", f"D-82 aplicada: sim. Bancredicard saiu; 1991, 1992 e 1994 com o Barcelona Atlético, nome de época rsssf:Bancredicard:1991-1994 (5 títulos com 2007 e 2016). {R}"),
 "DOM1-006": ("corrigido", f"D-83 aplicada: sim. 'La Romana' próprio em 2005 e 2007 (inclui Bayaguana 0-2 La Romana de 04/09/2005; 2007 8º); 2006 'La Romana (seleção provincial)'; o Delfines del Este fica só com rsssf:La Romana:2014. {R}"),
 "DOM1-007": ("corrigido", f"D-84 aplicada: sim. 2006: San Cristóbal, La Romana, Puerto Plata, Bayaguana, Salcedo e Castillo com '(seleção provincial)', sem ligar a clube; vice 'San Cristóbal (seleção provincial)'; campeão La Vega como estava (nota da en no relatório). {R}"),
 "DOM1-008": ("corrigido", f"11 mandos invertidos com o placar (2015-03-08 Moca 0-0 Bauger, 2015-05-17 Bauger 3-2 Moca, 2016-05-28 Moca 1-1 Cibao, 2016-06-19 Moca 1-1 Pantoja, 2018-04-15 Pantoja 2-3 O&M, 2018-05-27 San Francisco 3-2 Pantoja, 2023-04-12 Vega Real 1-1 Pantoja, 2023-08-05 Cibao 1-1 Atlántico, 2023-08-12 Moca 0-0 Pantoja, 2023-09-23 Pantoja 0-1 Moca, 2024-03-09 O&M 2-1 Moca); o de 2018-09-26 (só o transfermarkt) fica, como a sugestão pedia; os 'mesmo mando 2x' de 2016, 2018 e 2023 sumiram. {R}"),
 "DOM1-009": ("corrigido", f"2018 San Francisco 0-1 Vega Real em 2018-09-16 e Pantoja 2-2 Moca em 2018-09-18; 2024 Pantoja 1-2 Cibao e Vega Real 0-0 Moca em 2024-05-05 (CONSERTA_TEXTO de chave para colchete). {R}"),
 "DOM1-010": ("corrigido", f"2001/02 e 2004/05 com vice Moca FC, fonte 'Wikipédia es (...; a RSSSF não dá o vice)', nota 'vice só na Wikipédia es' na linha e na edição. {R}"),
 "DOM1-011": ("corrigido", f"D-75 aplicada: sim. artilheiros.csv com 11 linhas em 10 edições onde duas fontes se conferem: 2007 Sarilux 18; 2015 Faña 17; 2016 Arias 11; 2018 Arrieta 18; 2019 Marisi 13; 2020 Jamesley 7; 2021 Díaz 18; 2022 Azcona 14; 2023 Becerra 18; 2024 Correa e Espinal 21. Fora pela D-75: 2017 (es 11 x en 10), 2025/26 (es 26 x en 20) e a Liga Mayor só com a en. {R}"),
 "DOM1-012": ("corrigido", f"Moca FC segue campeão de 1975 e 1984; a nota ('a mesma página da RSSSF diz que o Moca foi 3º em 1975'; en 'Unknown') está em EXPLICACOES e no relatório docs/coleta/dom-1.md, onde a sugestão mandava (a observação do edicoes.csv não mudou). {R}"),
 "DOM1-013": ("corrigido", f"2020: tabelas_publicadas com Zona Norte (Cibao 11, Atlántico 10, Vega Real 7, Jarabacoa 2) e Zona Sur; os oito com fonte 'RSSSF (domrep2020 ...)'; conferência 2 tabelas ok. {R}"),
 "DOM1-014": ("corrigido", f"tabelas da liguilla de 2018 e 2021 a 2025/26 com fase 'Fase final' (6 linhas cada) e grupo vazio; classificação igual. {R}"),
 "DOM1-015": ("corrigido", f"o recado diz 'não feito', mas o documentar.py do mesmo commit separa as listas: a ficha diz 'menos jogos: nenhuma' e 'mais jogos: 2007 (81 de 80), 2010 (84 de 79), 2011/12 (30 de 29), 2015 (96 de 95), 2024 (121 de 120)'; 'Nicarágua' sumiu da ficha e do baixar_rsssf.py. {R}"),
 "DOM1-016": ("nao-e-erro", "D-85 A (16/12): Baninter separado do Don Bosco Jarabacoa até uma 2ª fonte; pacote como a decisão (Baninter 1994-2002, campeão 2001/02 e 2002/03), registrado na docstring de clubes_dom.py. D-85 aplicada: sim. no ar: igual ao pacote"),
 "DOM1-017": ("nao-e-erro", "D-86 A (16/12): Salcedo (2005) e Salcedo FC (2025/26) separados; pacote como a decisão; o de 2006 virou 'Salcedo (seleção provincial)' (D-84). D-86 aplicada: sim. no ar: igual ao pacote (menos o 2006, que falta recarga)"),
 "DOM1-018": ("corrigido", f"Jarabacoa FC só com ogol:'Jarabacoa  FC':2018-2022 e rsssf (OGOL_FORA tira o 'ogol:Don Bosco'). MAS o 'ogol:Don Bosco:2023-2026' foi parar no Moca FC (regressão: CC7-N01). {R}"),
 "GUY1-001": ("corrigido", f"D-99 aplicada: sim. Pouderoyen saiu; Seawall United (Pouderoyen, Essequibo Islands-West Demerara) com rsssf:Pouderoyen:1992-1998, Seawall 2010-2012, Seawall United 2009; jogos de 1992, 1994/95 e 1998 no Seawall United. {R}"),
 "GUY1-002": ("corrigido", f"D-100 aplicada: sim. 'Beacons (Bartica)' (Bartica, Cuyuni-Mazaruni) com rsssf:Beacons:1992 e rsssf:YSM Beacons:1998; Beacon FC (Georgetown) com 1995 e 2000; a dúvida do NBIC 1998 está na observação da edição. {R}"),
 "GUY1-003": ("corrigido", f"1995/96: Uitvlugt x Pele FC (21/01/1996) W.O. para o Pele e Cougars x Uitvlugt (19/02/1996) W.O. para o Uitvlugt, com a nota inteira ('awarded to ...'); Uitvlugt 1-3 Pele (11/02) sem 'jogo repetido'. {R}"),
 "GUY1-004": ("corrigido", f"2000/01 Topp XX x Beacon (26/10) awd sem gols com a nota inteira ('... on appeal awarded loss to both teams'); Milerock x Santos (05/12/2000) W.O. para o Milerock ('Santos dns'); 2019 GDF 2-1 Victoria Kings (05/04) com a nota inteira e 3 autores (gols 469 -> 472). {R}"),
 "GUY1-005": ("corrigido", f"2015/16: Finale liga/pontos_corridos no fases.csv; formato 'pontos corridos + mata-mata + pontos corridos + mata-mata'; classificação igual. {R}"),
 "GUY1-006": ("corrigido", f"1992 Primeira fase mata_mata/jogo_unico e 1998 mata_mata/ida_volta, formato 'mata-mata'; 1994/95 e 1995/96: os grupos A e B na observação da edição (a sugestão aceitava a nota). {R}"),
 "GUY1-007": ("corrigido", f"D-75 aplicada: sim. artilheiros.csv: 2000/01 Matthew Pollard (Netrockers) 16 e 2019 Delon Lanferman (Den Amstel) 9, RSSSF + Wikipédia en; as outras ficam sem (uma fonte). {R}"),
 "GUY1-008": ("corrigido", f"2010 e 2016/17 sem marca, com a nota na observação da edição ('a Wikipédia en dá Topp XX e Liquid Gold como rebaixados; a RSSSF não marca'; 2016/17 'replaced'). {R}"),
 "GUY1-009": ("corrigido", f"2000/01 Paradise ajuste -1 com a observação 'pontos da tabela com (?) na RSSSF; a conta V/E/D dá 23 (não é punição)'; dúvida de Victoria Kings e Camptown ('[15 2 5 47?]') na observação da edição. {R}"),
 "GUY1-010": ("corrigido", f"D-37 mantida; observação da edição com os clubes fora da classificação: 1991/92 1 (Pele FC), 1994/95 8 e 1995/96 7, com os nomes. {R}"),
 "GUY1-011": ("corrigido", f"2009/10 com nome_oficial 'GFF Super League 2009' e nota de que o rótulo é o da lista de campeões. {R}"),
 "GUY1-012": ("corrigido", f"Den Amstel: cidade 'Den Amstel', região Essequibo Islands-West Demerara. {R}"),
 "GUY1-013": ("corrigido", f"o recado diz 'não feito', mas a ficha regerada já separa: 'menos jogos: nenhuma'; 'mais jogos: 2012/13 (90 de 87), 2013/14 (121 de 120)'; último commit do pacote 56be6d25. {R}"),
 "PUR1-001": ("corrigido", f"D-117 aplicada: sim. 2010 com 31 jogos (grupos A e B com tabela, semifinais ida e volta, 3º Sevilla 4-1 Mayagüez, final River Plate 1-0 e 2-0 Islanders), vice Puerto Rico Islanders (Bayamón, clube novo), classificação de 8 (3º Sevilla). {R}"),
 "PUR1-002": ("corrigido", f"D-118 aplicada: sim. Edições 1982 e 1990 só com o campeão Guayama FC (futbolboricua + Wikipédia); 1994 Don Bosco com a nota do 'Rafael Santiago'. {R}"),
 "PUR1-003": ("corrigido", f"D-119 aplicada: sim. 1915 e 1920 no Real San Juan FC (rsssf:San Juan FC:1915-1920), 5 títulos; cadastro 'San Juan FC (1915–1920)' saiu. {R}"),
 "PUR1-004": ("corrigido", f"D-120 aplicada: sim. Guayama FC com 11 títulos (1964, 1971, 1974, 1976, 1977, 1982, 1983, 1985, 1987, 1990, 1991) e os nomes de época Interguayamés, Atlético Guayamés, Brujos, Guayama Cruz Azul; 3 cadastros saíram. {R}"),
 "PUR1-005": ("corrigido", f"D-121 aplicada: sim. Vaqueros de Bayamón (2005, grupo 2) no Bayamón FC com rsssf:Vaqueros:2005; Bayamón-Lincoln à parte. {R}"),
 "PUR1-006": ("corrigido", f"D-122 aplicada: sim. Os 7 jogos e a linha (7º, 1-0-6, 5-40) do Apertura 2023 no Guaynabo Gol; Guaynabo FC só 2024-2026. {R}"),
 "PUR1-007": ("corrigido", f"1998/99: vice Academia Quintana, pontos_vitoria 3; classificação com 1º 36 e 2º 33 (os outros 7 fora, D-38). {R}"),
 "PUR1-008": ("corrigido", f"2016 com os 14: Metropolitan e Bayamón no topo, os outros pela soma das tabelas (3 Quintana 54, 4 Atlético Fajardo 44 ... 14 Fénix 1), fonte 'soma das tabelas publicadas'. {R}"),
 "PUR1-009": ("corrigido", f"2000/01: gols pró e contra vazios nos 9, com a nota 'a tabela da RSSSF repete os de 1999/00' na edição; 1999/00 com a nota da página. {R}"),
 "PUR1-010": ("corrigido", f"2005: 15 jogos e 8 linhas nos grupos 1 e 2 (fases '2 grupos'); os 4 de 'Rounds 1-2' sem rodada; Huracanes 1-0 Mayagüez e Quintana 1-0 Magic sem a data inferida de 23/10. {R}"),
 "PUR1-011": ("corrigido", f"2025 Apertura: 10/08 San Juan FC 2-2 DS Edusoccer e 04/10 DS Edusoccer 3-2 San Juan FC; o de 13/09 fica. {R}"),
 "PUR1-012": ("corrigido", f"2011: River Plate 4-1 Mayagüez em Quartas de final e Leones 2-1 River Plate em Semifinal (mata-mata); 2023 Clausura: os 2 jogos de 20/05 em Quartas de final (mata-mata, jogo único). {R}"),
 "PUR1-013": ("corrigido", f"relatório: 'Pontos: 2 por vitória até 1999/00 (1998/99 com 3); 3 de 2000/01 em diante'; ficha: 'menos jogos: nenhuma', 'mais jogos: 2013 (79 de 78)' (o 'não feito' do recado já está feito pelo documentar.py). {R}"),
 "PUR1-014": ("corrigido", f"'2024 Apertura' e '2025 Clausura' (temporada e nome_oficial), os 48 e 90 jogos iguais. {R}"),
 "PUR1-015": ("corrigido", f"'Millonarios FC' (campeão 1959), com rsssf:Millionarios FC:1959 como nome da fonte. {R}"),
 "PUR1-016": ("corrigido", f"Don Bosco (Porto Rico): cidade e região San Juan. {R}"),
 "PUR1-017": ("corrigido", f"D-123 aplicada: sim. 'CF Maunabo' (Maunabo) com os 14 jogos de 2001/02; Leones de Maunabo só 2013 e 2015. {R}"),
 "PUR1-018": ("corrigido", f"28/10/2026 Caguas 5-0 Quintana (awd) fica, com a observação 'o transfermarkt dá 3-0 e a Wikipédia en o placar de campo 2-3; fica o 5-0 da página'. {R}"),
 "PUR1-019": ("corrigido", f"2014: 'FC Leones (Ponce)' no Leones FC de Ponce, com a dúvida (en liga ao Leones de Maunabo) na observação da edição. {R}"),
}

NOVOS = [
 ["CC7-N01", "dom-1", "E clubes / escudos (regressão do 56be6d25)", "2023 a 2025/26", "Moca FC",
  "pacote: clubes.csv Moca FC com nomes_fonte 'ogol:Don Bosco:2023-2026|ogol:Moca FC:2015-2026|rsssf:Moca:2007-2014|rsssf:Moca FC:2015-2025' (em e3514d61 o 'ogol:Don Bosco' estava no Jarabacoa FC; o Moca FC não o tinha)",
  "o 'Don Bosco' do ogol (página 237269) joga CONTRA o Moca FC: cache data/cache/ogol-dom-1/179503.json, 19/03/2023 'Moca FC 2-0 Don Bosco' (mandante_id 36927 = Moca FC, visitante_id 237269); é o time que a RSSSF chama de Jarabacoa FC em 2023-2026. A causa: o OGOL_FORA do importar.py tira o nome só do Jarabacoa FC, e o nomes_ogol.acrescentar() chama clubes_dom.clube('Don Bosco', 2023), que pela regra 'Don Bosco sem cidade, ano >= 2010 -> Moca FC' liga o nome ao Moca. Risco: o escudo do Moca FC (13 títulos) sair da página do 'Don Bosco' | SUGESTÃO: 'ogol:Don Bosco' em nenhum clube (ex.: OGOL_FORA também com 'Moca FC': {'ogol:Don Bosco'}, ou o filtro valer para todos os clubes; ou a regra do 'Don Bosco' sem cidade em clube() só de 2010 a 2014); conferir o escudo do Moca FC na folha de escudos; fonte: data/cache/ogol-dom-1/179503.json (https://www.ogol.com.br/jogo/2023-03-19-moca-fc-don-bosco/9745665); mexer em: coleta/dom-1/importar.py (OGOL_FORA) e/ou coleta/dom-1/clubes_dom.py (clube())",
  "https://www.ogol.com.br/jogo/2023-03-19-moca-fc-don-bosco/9745665 ; data/cache/ogol-dom-1/179503.json", "baixa", "coleta-concacaf", "aberto"],
 ["CC7-N02", "dom-1", "C datas (regressão do 56be6d25, código comum)", "2005", "Don Bosco Jarabacoa; Sporting (República Dominicana); Bayaguana; La Romana",
  "pacote: as duas semifinais de 2005 (Don Bosco Jarabacoa bt Sporting; Bayaguana bt La Romana) estão sem data (em e3514d61: 2005-12-10) e a observação diz só 'vitória do X sem placar conhecido (a página diz só quem venceu)', sem o 'data entre 10/12/2005 e 11/12/2005'",
  "RSSSF domrep06: 'Semifinals [Dec 10,11]'. A decisão do Guilherme de 23/12 (intervalo de datas) manda deixar o jogo sem data COM 'data entre ... (a página dá só o intervalo)' na observação; o 3º lugar e a final da mesma página ('[Dec 17,18]') têm a nota. A causa está no código comum: coleta/comum-concacaf/rsssf_concacaf.py (leitura dos jogos: 'if txt and j[\"nota\"].strip() not in (\"bt\", \"lt\")') descarta o intervalo quando a nota é só a marca 'bt'/'lt', para não quebrar o teste x.nota in ('bt','lt') dos importar.py. O mesmo aparece (jogos 'sem placar conhecido' que perderam a data sem 'data entre'; não conferi as páginas) em ber-1 2001/02 (1), cub-1 2001/02 e 2003 (7), dma-1 2006/07 (1) e lca-1 2003/04 (1) | SUGESTÃO: guardar o intervalo num campo próprio do Jogo (ex.: Jogo.intervalo) e os importar.py juntarem 'data entre ...' à observação também nos 'bt'/'lt'; fonte: https://www.rsssf.org/tablesd/domrep06.html ; mexer em: coleta/comum-concacaf/rsssf_concacaf.py (texto_intervalo e a nota do jogo) e coleta/dom-1/importar.py (obs dos 'bt'/'lt')",
  "https://www.rsssf.org/tablesd/domrep06.html", "baixa", "coleta-concacaf", "aberto"],
]


def main():
    ids = [r["id"] for r in csv.DictReader(open(S + r"\abertos_CC7.csv", encoding="utf-8"))]
    assert sorted(ids) == sorted(REC), set(ids) ^ set(REC)
    with open(S + r"\reconf_CC7.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "situacao_nova", "nota"])
        for i in ids:
            w.writerow([i, *REC[i]])
    with open(S + r"\novos_CC7.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade",
                    "quem_corrige", "situacao"])
        w.writerows(NOVOS)
    print(len(ids), "ids;", len(NOVOS), "novos")


if __name__ == "__main__":
    main()
