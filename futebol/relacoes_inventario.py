"""Relações do inventário: o que é parte de outra competição (não é campeonato à parte), as repetidas e os slugs.
Cada dicionário vai por país (o código do campo pais: "BRA", "ARG", "CONMEBOL", "MUNDO"...).
Importado por juntar_inventario.py."""

# slugs dados à mão: (UF ou "", nome) -> slug do projeto. Confira antes em data/coleta/<slug>/pacote/competicao.json.
# "" tira o slug automático (a liga nacional da divisão N ganha <pais>-N quando o pacote existe).
SLUGS = {"BRA": {("", "Campeonato Brasileiro Série A"): "bra-serie-a", ("", "Campeonato Brasileiro Série B"): "bra-serie-b",
                 ("", "Campeonato Brasileiro Série C"): "bra-serie-c", ("", "Campeonato Brasileiro Série D"): "bra-serie-d",
                 ("", "Copa do Brasil"): "bra-copa-do-brasil"},
         # o pacote arg-copa-liga tem também a Copa de la Superliga (2019); o slug fica com a da Liga Profesional
         "ARG": {("", "Copa Argentina"): "arg-copa", ("", "Copa de la Liga Profesional"): "arg-copa-liga",
                 ("", "Supercopa Argentina"): "arg-supercopa", ("", "Supercopa Internacional"): "arg-supercopa-internacional",
                 # o pacote arg-trofeo-campeones tem também o Trofeo de Campeones de la Superliga (2019)
                 ("", "Trofeo de Campeones de la Liga Profesional"): "arg-trofeo-campeones",
                 ("", "Copa Campeonato"): "arg-copa-campeonato"},
         "CHI": {("", "Copa Chile"): "chi-copa"},
         "COL": {("", "Copa Colombia"): "col-copa"},
         "ECU": {("", "Copa Ecuador"): "ecu-copa"},   # o pacote tem também a edição de 1970 (linha Copa Ecuador (1970))
         "PAR": {("", "Copa Paraguay"): "par-copa"},
         "URU": {("", "Copa AUF Uruguay"): "uru-copa"},
         "VEN": {("", "Copa Venezuela"): "ven-copa"},
         "BOL": {("", "Copa Bolivia (Ascenso)"): "bol-3"},
         # Oceania: as copas, as 2ªs que não são liga nacional e as 1ªs em que o pacote é outra linha
         "NZL": {("", "Chatham Cup"): "nzl-copa", ("", "Northern League"): "nzl-2"},
         "SOL": {("", "Knockout Championship"): "sol-copa"},
         "FIJ": {("", "Fiji FA Cup Tournament"): "fij-copa"},
         "NCL": {("", "Coupe de Calédonie"): "ncl-copa"},
         "TAH": {("", "Coupe de Polynésie"): "tah-copa"},
         # o pacote png-1 é a NSL / Premier Soccer League desde 2006, não o National Club Championship
         "PNG": {("", "Papua New Guinea Premier Soccer League"): "png-1"},
         "VAN": {("PVL", "Port Vila Football League"): "van-2"},
         "COK": {("", "Cook Islands Cup"): "cok-copa"},
         "SAM": {("", "Samoa Cup"): "sam-copa"},
         "ASA": {("", "FFAS President's Cup"): "asa-copa"},
         "TGA": {("", "Tonga Cup"): "tga-copa"},
         "TUV": {("", "Independence Cup"): "tuv-copa"},
         # o pacote kir-1 é o Te Runga (seleções de ilha, desde 1984); a KIFF Pro League (2026) fica sem slug
         "KIR": {("", "Te Runga"): "kir-1"}}

# repetidas: (escopo da que sai, nome da que sai) -> (UF, nome da que fica, nota para a observação da que fica)
REPETIDAS = {"BRA": {
    ("regional", "Torneio Quadrangular Prefeito Lineu Prestes"): ("SP", "Torneio Prefeito Lineu Prestes", ""),
    ("regional", "Torneio Roberto Ugolini"): ("SP", "Troféu Roberto Ugolini", ""),
    ("regional", "Torneio Maria Quitéria"): ("BA", "Taça Maria Quitéria", ""),
    ("regional", "Torneio Roquete Reis"): ("DF", "Torneio Roquette Reis", ""),
    ("regional", "Torneio Quadrangular Gilberto Alves"): ("GO", "Torneio Gilberto Alves", ""),
    ("regional", "Torneio Baltasar de Castro"): ("GO", "Torneio Baltazar de Castro", ""),
    ("regional", "Torneio Quadrangular Leonino Caiado"): ("GO", "Copa Leonino Caiado", ""),
    ("regional", "Copa Minas"): ("MG", "Copa Minas", "a edição de 1967 com MG RJ e SP"),
    ("regional", "Torneio Quadrangular de Belo Horizonte"): ("MG", "Copa Minas", "a RSSSF lista as mesmas edições como Torneio Quadrangular de Belo Horizonte (1948-1967)"),
}}

# (UF ou "" para nacional/regional, filho, pai, o que representa, já está no pacote do pai[, UF do pai se for outra])
PARTES = {"BRA": [
    ("", "Taça Brasil", "Campeonato Brasileiro Série A",
     "É o Campeonato Brasileiro de 1959 a 1968: a CBF unificou os títulos em 2010. No site, já são edições da Série A.", True),
    ("", "Torneio Roberto Gomes Pedrosa", "Campeonato Brasileiro Série A",
     "É o Campeonato Brasileiro de 1967 a 1970 (o Robertão): a CBF unificou os títulos em 2010. No site, já são edições da Série A.", True),
    ("", "Copa dos Campeões Estaduais", "Campeonato Brasileiro Série A",
     "A edição de 1937 (Torneio dos Campeões) a CBF reconhece como Campeonato Brasileiro desde 2023 e já é a 1ª edição da Série A no site. Falta a de 1920.", False),
    ("", "Torneio do Norte", "Copa Norte-Nordeste",
     "Fase classificatória dos clubes do Norte para a Copa Norte-Nordeste da CBD; não é campeonato à parte.", False),
    ("", "Torneio Ricardo Teixeira", "Torneio Rio-São Paulo", "2ª divisão do Torneio Rio-São Paulo de 1993.", False),
    # São Paulo
    ("SP", "Campeonato Paulista da LPF (paralelo à APEA)", "Campeonato Paulista Série A1",
     "Campeonato paralelo à APEA; a FPF reconhece os títulos como Campeonato Paulista. No site, já são as edições (LPF) de 1913 a 1916.", True),
    ("SP", "Campeonato Paulista da LAF", "Campeonato Paulista Série A1",
     "Campeonato paralelo à APEA; a FPF reconhece os títulos como Campeonato Paulista. No site, já são as edições (LAF) de 1926 a 1929.", True),
    ("SP", "Campeonato Paulista da APEA (fase final paralela)", "Campeonato Paulista Série A1",
     "Campeonato paralelo à LPF em 1935-1936; a FPF reconhece os dois. No site, já são as edições (APEA) de 1935 e 1936.", True),
    ("SP", "Campeonato Paulista da Federação Paulista de Football", "Campeonato Paulista Série A1",
     "Campeonato paralelo de 1933-1934 (FPF ligada à CBD); a FPF reconhece os títulos como Paulista. Ainda não está no site.", False),
    ("SP", "Supercampeonato Paulista", "Campeonato Paulista Série A1",
     "Torneio à parte que a FPF reconhece como título paulista de 2002 (o ano teve dois campeões). Ainda não está no site.", False),
    ("SP", "Campeonato do Interior da APEA", "Campeonato Paulista Série A2",
     "Edições homologadas pela FPF em 2021 como Série A2 (o 2º nível da época).", False),
    ("SP", "Divisões inferiores da LAF", "Campeonato Paulista Série A2", "Divisões de acesso da LAF, contadas na linha da Série A2.", False),
    ("SP", "Divisão Intermediária (LPF e LFESP)", "Campeonato Paulista Série A2", "Divisão de acesso da LPF e da LFESP, contada na linha da Série A2.", False),
    ("SP", "Campeonato de amadores da FPFA", "Campeonato Paulista Série A2",
     "Homologado pela FPF em 2021 na linha da A2 (a Wikipédia em português põe na A3).", False),
    ("SP", "Campeonato Paulista do Interior", "Campeonato Paulista Série A1", "Título do melhor do interior, dentro do Paulistão; não é campeonato à parte.", False),
    ("SP", "Taça Independência", "Campeonato Paulista Série A1", "Disputa paralela dentro do Paulistão de 2023 (9º ao 14º colocados).", False),
    # Rio de Janeiro
    ("RJ", "Campeonato Carioca da AFRJ", "Campeonato Carioca - Série A",
     "Campeonato paralelo de 1912. No site, já é a edição (AFRJ) de 1912 do Carioca.", True),
    ("RJ", "Campeonato Carioca da AMEA/FMD", "Campeonato Carioca - Série A",
     "Campeonato paralelo à LCF em 1933-1936; a FERJ reconhece os dois. No site, já são as edições (AMEA e FMD).", True),
    ("RJ", "Campeonato Carioca da LCF (profissional)", "Campeonato Carioca - Série A",
     "Campeonato paralelo à AMEA/FMD em 1933-1936; a FERJ reconhece os dois. No site, já são as edições (LCF).", True),
    ("RJ", "Campeonato Carioca da LMDT (dissidência AMEA)", "Campeonato Carioca - Série A",
     "Campeonato paralelo: a edição de 1924 é reconhecida e já está no site; as de 1925 a 1932 não são reconhecidas.", False),
    ("RJ", "Torneio Independência", "Campeonato Carioca - Série A",
     "Disputa paralela dentro do Carioca (clubes fora dos 4 grandes, vagas na Copa do Brasil).", False),
    # Minas Gerais
    ("MG", "Campeonato Mineiro da AMEG", "Campeonato Mineiro - Módulo I",
     "Campeonato paralelo de 1932 (dois campeões reconhecidos). No site, já é a edição (AMEG) de 1932.", True),
    ("MG", "Campeonato Mineiro da AMET", "Campeonato Mineiro - Módulo I", "Liga dissidente de 1926; título não reconhecido pela FMF.", False),
    ("MG", "Campeonato Mineiro - fase Estadual", "Campeonato Mineiro - Módulo I",
     "Trilha estadual (clubes do interior) que correu ao lado da da Cidade em 1933-1934; não é campeonato à parte.", False),
    # Espírito Santo
    ("ES", "Taça Cidade de Vitória", "Campeonato Capixaba - Série A",
     "Campeonato da capital: as edições de 1917 a 1929 contam como Capixaba; de 1930 a 1972 foi campeonato da cidade.", False),
    ("ES", "Campeonato Sulino", "Campeonato Capixaba - Série A", "Fase do interior sul: o campeão ia à Taça Estadual (o Capixaba).", False),
    # Goiás
    ("GO", "Campeonato Citadino de Goiânia", "Campeonato Goiano",
     "As edições de 1944 a 1961 são contadas como Campeonato Goiano e já estão no site; 1938-1943 foi o precursor.", True),
    ("GO", "Campeonato Citadino de Anápolis", "Campeonato Estadual de Goiás (Supercampeonato)",
     "Liga de Anápolis cujo campeão ia à fase estadual (Supercampeonato).", False),
    ("GO", "Campeonato Goiano do Interior", "Campeonato Estadual de Goiás (Supercampeonato)", "Fase do interior que levava à fase estadual (Supercampeonato).", False),
    # Norte e Nordeste
    ("AM", "Campeonato Amazonense dissidente da AMSA", "Campeonato Amazonense", "Campeonato dissidente de 1929, não concluído.", False),
    ("AM", "Torneio da CBD de 1966", "Campeonato Amazonense",
     "É a edição de 1966 reconhecida do Amazonense (a da FAF não foi); já está no site.", True),
    ("PA", "Campeonato Paraense da Liga Atlética Paraense", "Campeonato Paraense", "Campeonato dissidente de 1932.", False),
    ("PI", "Campeonato da Liga Sportiva Parnahybana", "Campeonato Piauiense",
     "Campeonato de Parnaíba, paralelo aos de Teresina e contado como estadual na era amadora.", False),
    ("RO", "Campeonato Estadual de Rondônia (amador)", "Campeonato Rondoniense",
     "Campeonato da FDR que correu ao lado do de Porto Velho (a linha oficial do Rondoniense).", False),
    ("DF", "Campeonato Brasiliense de Profissionais (Departamento Autônomo da FDB)", "Campeonato Brasiliense",
     "Divisão profissional paralela ao campeonato amador (tentativa de 1964-1966).", False),
    ("SC", "Campeonato da Associação Catarinense de Desportos (ACD)", "Campeonato Catarinense - Série A",
     "Dissidência de Joinville; a federação reconheceu como campeonato da cidade, não como estadual.", False),
    ("TO", "Torneio da Integração do Norte", "Campeonato Tocantinense", "Antecessor do Tocantinense (norte de Goiás), não reconhecido.", False),
],
    # América do Sul (etapa 1, 23/12/2026): da conferência, as de confiança alta e média
    "ARG": [
    ("", "Primera División de la Federación Argentina de Football", "Primera División",
     "Liga dissidente da FAF, paralela à AAF de 1912 a 1914 (reunificada em 1915); a AFA conta os títulos como de Primera División. "
     "No pacote arg-1, já são edições (ligas rivais).", True),
    ("", "Primera División de la Asociación Amateurs de Football", "Primera División",
     "Liga dissidente da AAm, paralela à AAF de 1919 a 1926 (fusão em 1927); a AFA conta os títulos como de Primera División. "
     "No pacote arg-1, já são edições.", True),
    ("", "Primera División de la Liga Argentina de Football", "Primera División",
     "A primeira liga profissional (LAF), da cisão de 1931, fundida com a AAF em 1934 na AFA; a AFA conta os títulos de 1931 a 1934 "
     "como de Primera División. No pacote arg-1, já são edições.", True),
    ("", "Primera División de la Asociación Amateurs Argentina de Football", "Primera División",
     "Campeonato amador da AAF ao lado da LAF profissional de 1931 a 1934; a AFA conta os títulos como de Primera División. "
     "No pacote arg-1, já são edições.", True),
    ("", "Campeonato Metropolitano", "Primera División",
     "Um dos dois campeonatos anuais da Primera División de 1967 a 1984 (só os clubes filiados direto à AFA); a AFA conta cada "
     "um como título de Primera. No pacote arg-1, já são edições.", True),
    ("", "Campeonato Nacional", "Primera División",
     "Um dos dois campeonatos anuais da Primera División de 1967 a 1985, aberto ao interior (via Torneo Regional); a AFA conta "
     "cada um como título de Primera. No pacote arg-1, já são edições.", True),
    ("", "Torneo Regional", "Campeonato Nacional",
     "Fase classificatória dos campeões das ligas do interior para o Campeonato Nacional (1967-1985); não é campeonato à parte, "
     "como o Torneio do Norte no Brasil.", False),
    ("S", "Federación Rosarina de Football", "Asociación Rosarina de Fútbol",
     "Liga dissidente de Rosário em 1913 (ligada à FAF), que voltou à Liga Rosarina em 1914; título paralelo ao de Rosário, "
     "reconhecido pela AFA (es.wiki).", False),
    ("S", "Asociación Amateurs Rosarina de Football", "Asociación Rosarina de Fútbol",
     "Liga dissidente de Rosário em 1920 e 1921, que voltou à Liga Rosarina em 1922; título paralelo ao de Rosário, "
     "reconhecido pela AFA (es.wiki).", False),
    ("S", "Liga Rosarina de Football (amadora, 1931-1934)", "Asociación Rosarina de Fútbol",
     "Campeonato dos clubes que ficaram na Liga Rosarina amadora ao lado da Asociación profissional de 1931 a 1934 (fundidas "
     "em 1934), como o AAF amador na Primera nacional. Falta confirmar quem reconhece.", False),
],
    "URU": [
    ("", "Campeonato Uruguayo de la Federación Uruguaya de Football (FUF)", "Primera División de Uruguay",
     "Liga dissidente da FUF, paralela à AUF de 1923 a 1925 (1925 inacabado); a AUF não reconhece os títulos (fora dos 123 "
     "oficiais; a RSSSF os soma no total de 126). No pacote uru-1, já são edições.", True),
    ("", "Campeonato del Consejo Provisorio", "Primera División de Uruguay",
     "Torneio de unificação de 1926, depois da volta dos clubes da FUF à AUF; a AUF não o conta entre os títulos oficiais. "
     "No pacote uru-1, já é a edição de 1926.", True),
],
    "PAR": [
    ("", "Campeonato de la Liga Centenario (1911-1917)", "Primera División de Paraguay",
     "Liga dissidente, paralela à Liga Paraguaya na era amadora (Liga Centenario de 1911 a 1915, Asociación Paraguaya de "
     "Fútbol em 1916 e 1917). A APF não conta os títulos: o historial oficial tem só a Liga Paraguaya nesses anos.", False),
],
    "BOL": [
    ("", "Copa Simón Bolívar (campeonato nacional 1960-1976)", "División Profesional del Fútbol Boliviano",
     "É o campeonato boliviano de 1960 a 1976 (Torneo Mayor de la República até 1963), entre campeões e vices departamentais; "
     "a FBF conta os títulos como nacionais. No pacote bol-1, já são edições.", True),
    ("", "Torneo Integrado Interdepartamental", "División Profesional del Fútbol Boliviano",
     "É o campeonato boliviano de 1954 a 1959 (AFLP, clubes de La Paz, Oruro e Cochabamba); as listas de campeões nacionais "
     "contam os títulos. No pacote bol-1, já são edições.", True),
    ("", "Torneo Nacional Mixto (Certamen Nacional Mixto)", "División Profesional del Fútbol Boliviano",
     "Edição de 1957 paralela ao Integrado (clubes da AFO e da AFC): a lista de campeões conta dois campeões em 1957. Falta "
     "confirmar o reconhecimento da FBF. No pacote bol-1, já é a edição de 1957/58.", True),
],
    "PER": [
    ("LMA", "Liga Peruana de Football", "Liga 1",
     "É a Primera División peruana de 1912 a 1921 (só Lima e Callao): a contagem corrente da FPF e da ADFP (que se diz "
     "fundada em 1912 como Liga Peruana de Football) conta esses títulos, sem ato formal de unificação. No pacote per-1, já "
     "são edições.", True, ""),
],
    # Europa, bloco 1 (23/12/2026)
    "ENG": [
    ("", "Football League First Division", "Premier League",
     "1ª divisão inglesa de 1888 a 1992, antes da Premier League. Não houve unificação formal (a Premier League guarda "
     "estatísticas próprias desde 1992), mas os títulos são contados juntos como campeonato inglês, e o pacote eng-1 já os "
     "tem como edições.", True),
],
    "GER": [
    ("", "Deutsche Fußballmeisterschaft (Endrunde)", "Bundesliga",
     "Fase final entre os campeões regionais que deu o título alemão de 1903 a 1963; a DFB conta esses títulos como "
     "campeonatos alemães, junto com os da Bundesliga. No pacote ger-1, já são edições.", True),
],
    "GDR": [
    ("", "Ostzonenmeisterschaft", "DDR-Oberliga",
     "Campeonato da zona de ocupação soviética de 1948 e 1949, antes da DDR-Oberliga; as listas de campeões da Alemanha "
     "Oriental o contam como os dois primeiros títulos. No pacote gdr-1, já são edições.", True),
],
    "ITA": [
    ("", "Girone Finale", "Serie A",
     "Fase final do campeonato italiano, que deu o título em várias edições até 1913 e em 1926-28; a FIGC conta esses "
     "títulos como scudetti.", False),
    ("", "Finale della Lega Nord", "Serie A",
     "Final da Lega Nord da Prima Divisione de 1922 a 1926, que apontava o finalista do Norte para a Finale Nazionale.", False),
    ("", "Finale Nazionale", "Serie A",
     "Final entre o campeão do Norte e o do Centro-Sul, que deu o título de 1913-14 a 1925-26; a FIGC conta os títulos.", False),
    ("", "Campionato Centro-Meridionale", "Serie A",
     "Seção Centro-Sul do campeonato italiano de 1912 a 1926; o campeão ia à Finale Nazionale.", False),
    ("", "Prima Divisione della CCI", "Serie A",
     "Campeonato paralelo da Confederazione Calcistica Italiana na cisão de 1921-22; a FIGC conta o título da Pro Vercelli "
     "como scudetto, ao lado do da Novese.", False),
    ("", "Campionato Federale di Prima Categoria", "Serie A",
     "Torneio paralelo de 1908, aberto a estrangeiros (Juventus); título anulado pela FIGC: o oficial de 1908 é o do "
     "Campionato Italiano.", False),
    ("", "Campionato Italiano di Prima Categoria", "Serie A",
     "Torneio paralelo de 1909, só com italianos (Juventus); renegado pela federação: o título de 1909 é o do Campionato "
     "Federale (Pro Vercelli).", False),
    ("", "Divisione Nazionale 1945-1946", "Serie A",
     "É a edição de 1945-46 da Serie A, em duas ligas e girone finale; a FIGC conta o título (Torino). No pacote ita-1, já é "
     "edição.", True),
    ("", "Scudetto Serie D", "Serie D",
     "Poule entre os campeões dos grupos que dá o título de campeão da Serie D (Scudetto Dilettanti desde 1992); não é "
     "campeonato à parte.", False),
],
    "ESP": [
    ("", "Campeonato de España 1910 (UECF)", "Copa del Rey",
     "Torneio paralelo da Unión Española de Clubs de Football em 1910; a RFEF conta os dois campeões de 1910 como edições da "
     "Copa del Rey.", False),
    ("", "Campeonato de España 1913 (UECF)", "Copa del Rey",
     "Torneio paralelo da UECF em 1913; a RFEF conta os dois campeões de 1913 como edições da Copa del Rey.", False),
    ("", "Campeonato Mancomunado Centro", "Campeonato Regional Centro",
     "Edições conjuntas do campeonato regional do Centro com Aragón ou o Sur, de 1931 a 1939; a Federación Castellana as conta "
     "como edições do regional.", False, "MD"),
    ("", "Campeonato Superregional Levante-Sur", "Campeonato Regional de Levante",
     "Edição de 1934-35 do superregional de Levante, com 2 clubes de Valencia, 2 de Murcia e 2 do Sur; a es.wikipedia a conta "
     "no palmarés do Levante.", False, "LEV"),
    ("", "Campeonato Mancomunado Guipúzcoa-Navarra", "Campeonato Regional de Guipúzcoa",
     "Nome do Campeonato de Guipúzcoa quando jogado junto com clubes de Navarra e de Aragón; os títulos contam no palmarés "
     "guipuscoano.", False, "SS"),
    ("GA", "Tercera Federación Grupo I (Galicia)", "Tercera Federación",
     "Grupo da divisão nacional do 5º nível (Tercera División até 2021, Tercera Federación desde então), organizada pela RFEF com a federação territorial; não é campeonato à parte.", False, ""),
    ("AS", "Tercera Federación Grupo II (Asturias)", "Tercera Federación",
     "Grupo da divisão nacional do 5º nível (Tercera División até 2021, Tercera Federación desde então), organizada pela RFEF com a federação territorial; não é campeonato à parte.", False, ""),
    ("CB", "Tercera Federación Grupo III (Cantabria)", "Tercera Federación",
     "Grupo da divisão nacional do 5º nível (Tercera División até 2021, Tercera Federación desde então), organizada pela RFEF com a federação territorial; não é campeonato à parte.", False, ""),
    ("PV", "Tercera Federación Grupo IV (País Vasco)", "Tercera Federación",
     "Grupo da divisão nacional do 5º nível (Tercera División até 2021, Tercera Federación desde então), organizada pela RFEF com a federação territorial; não é campeonato à parte.", False, ""),
    ("CT", "Tercera Federación Grupo V (Cataluña)", "Tercera Federación",
     "Grupo da divisão nacional do 5º nível (Tercera División até 2021, Tercera Federación desde então), organizada pela RFEF com a federação territorial; não é campeonato à parte.", False, ""),
    ("VC", "Tercera Federación Grupo VI (Comunidad Valenciana)", "Tercera Federación",
     "Grupo da divisão nacional do 5º nível (Tercera División até 2021, Tercera Federación desde então), organizada pela RFEF com a federação territorial; não é campeonato à parte.", False, ""),
    ("MD", "Tercera Federación Grupo VII (Comunidad de Madrid)", "Tercera Federación",
     "Grupo da divisão nacional do 5º nível (Tercera División até 2021, Tercera Federación desde então), organizada pela RFEF com a federação territorial; não é campeonato à parte.", False, ""),
    ("CL", "Tercera Federación Grupo VIII (Castilla y León)", "Tercera Federación",
     "Grupo da divisão nacional do 5º nível (Tercera División até 2021, Tercera Federación desde então), organizada pela RFEF com a federação territorial; não é campeonato à parte.", False, ""),
    ("AN", "Tercera Federación Grupo IX (Andalucía Oriental y Melilla)", "Tercera Federación",
     "Grupo da divisão nacional do 5º nível (Tercera División até 2021, Tercera Federación desde então), organizada pela RFEF com a federação territorial; não é campeonato à parte.", False, ""),
    ("AN", "Tercera Federación Grupo X (Andalucía Occidental y Ceuta)", "Tercera Federación",
     "Grupo da divisão nacional do 5º nível (Tercera División até 2021, Tercera Federación desde então), organizada pela RFEF com a federação territorial; não é campeonato à parte.", False, ""),
    ("IB", "Tercera Federación Grupo XI (Islas Baleares)", "Tercera Federación",
     "Grupo da divisão nacional do 5º nível (Tercera División até 2021, Tercera Federación desde então), organizada pela RFEF com a federação territorial; não é campeonato à parte.", False, ""),
    ("CN", "Tercera Federación Grupo XII (Canarias)", "Tercera Federación",
     "Grupo da divisão nacional do 5º nível (Tercera División até 2021, Tercera Federación desde então), organizada pela RFEF com a federação territorial; não é campeonato à parte.", False, ""),
    ("MC", "Tercera Federación Grupo XIII (Región de Murcia)", "Tercera Federación",
     "Grupo da divisão nacional do 5º nível (Tercera División até 2021, Tercera Federación desde então), organizada pela RFEF com a federação territorial; não é campeonato à parte.", False, ""),
    ("EX", "Tercera Federación Grupo XIV (Extremadura)", "Tercera Federación",
     "Grupo da divisão nacional do 5º nível (Tercera División até 2021, Tercera Federación desde então), organizada pela RFEF com a federação territorial; não é campeonato à parte.", False, ""),
    ("NC", "Tercera Federación Grupo XV (Navarra)", "Tercera Federación",
     "Grupo da divisão nacional do 5º nível (Tercera División até 2021, Tercera Federación desde então), organizada pela RFEF com a federação territorial; não é campeonato à parte.", False, ""),
    ("RI", "Tercera Federación Grupo XVI (La Rioja)", "Tercera Federación",
     "Grupo da divisão nacional do 5º nível (Tercera División até 2021, Tercera Federación desde então), organizada pela RFEF com a federação territorial; não é campeonato à parte.", False, ""),
    ("AR", "Tercera Federación Grupo XVII (Aragón)", "Tercera Federación",
     "Grupo da divisão nacional do 5º nível (Tercera División até 2021, Tercera Federación desde então), organizada pela RFEF com a federação territorial; não é campeonato à parte.", False, ""),
    ("CM", "Tercera Federación Grupo XVIII (Castilla-La Mancha)", "Tercera Federación",
     "Grupo da divisão nacional do 5º nível (Tercera División até 2021, Tercera Federación desde então), organizada pela RFEF com a federação territorial; não é campeonato à parte.", False, ""),
],
    "CONMEBOL": [
    ("", "Copa Campeonato del Río de la Plata", "Copa Aldao",
     "Edição paralela da Copa Aldao em 1923, entre os campeões das ligas dissidentes AAm (Argentina) e FUF (Uruguai). "
     "Falta confirmar se a AFA conta esta edição (a AUF não reconhece a FUF).", False),
],
    "MUNDO": [
    ("", "Derby de las Américas de la FIFA", "Copa Intercontinental de la FIFA",
     "Fase da Copa Intercontinental da FIFA desde 2024 (campeão da CONCACAF x campeão da CONMEBOL), com troféu próprio; "
     "não é competição à parte.", False),
    ("", "Copa África-Asia-Pacífico de la FIFA", "Copa Intercontinental de la FIFA",
     "Fase da Copa Intercontinental da FIFA desde 2024 (vencedor de AFC x OFC contra o campeão da CAF), com troféu próprio; "
     "não é competição à parte.", False),
    ("", "Copa Challenger de la FIFA", "Copa Intercontinental de la FIFA",
     "Fase da Copa Intercontinental da FIFA desde 2024 (vencedores do Derby e da Copa África-Asia-Pacífico), com troféu "
     "próprio; não é competição à parte.", False),
],
    # Europa, bloco 2 (23/12/2026)
    "NED": [
    ("", "Landskampioenschap (kampioenscompetitie)", "Eredivisie",
     "Fase final entre os campeões das Eerste Klassen distritais, que deu o título holandês de 1897-98 a 1955-56; a KNVB "
     "conta esses títulos como de campeão holandês, junto com os da Eredivisie. No pacote ned-1, já são edições.", True),
],
    "POL": [
    ("", "Mistrzostwa Polski (turniej finałowy)", "Ekstraklasa",
     "Torneio final entre os campeões regionais, que deu o título polonês de 1921 a 1926 e em 1946 e 1947; a PZPN conta "
     "esses títulos como de campeão polonês, junto com os da liga. No pacote pol-1, já são edições.", True),
],
    "GRE": [
    ("", "Panellinio Protathlima", "Super League 1",
     "Fase nacional entre os campeões das associações regionais, que deu o título grego de 1927-28 a 1958-59; a HFF conta "
     "esses títulos como campeonato grego. No pacote gre-1, já são edições.", True),
    ("", "Periferiako Protathlima", "Panellinio Protathlima",
     "Fase prévia do Panellinio Protathlima para os clubes do interior (1953-1959): não dava título; o vencedor de cada "
     "grupo ia à fase final.", False),
],
    "DEN": [
    ("", "Landsfodboldturneringen", "Superligaen",
     "Campeonato dinamarquês de 1912-13 a 1926-27 (campeão de Copenhague contra o das províncias); a DBU conta esses "
     "títulos na lista contínua de campeões. No pacote den-1, já são edições.", True),
    ("", "Krigsturneringen", "Superligaen",
     "Torneios de guerra de 1940-41 a 1944-45, no lugar da liga suspensa; a DBU conta os vencedores como campeões "
     "dinamarqueses. No pacote den-1, já são edições.", True),
    ("", "Provinsmesterskabsturneringen", "Landsfodboldturneringen",
     "Fase provincial do campeonato dinamarquês de 1913 a 1927: o vencedor ia à final contra o campeão de Copenhague; não "
     "dá título nacional (de 1928 a 1931 foi um torneio à parte).", False),
],
    "TUR": [
    ("", "Federasyon Kupası", "Süper Lig",
     "Primeiro campeonato nacional profissional, em 1956-57 e 1957-58; a TFF considera os dois títulos campeonatos turcos "
     "(nota de 25/03/2002). No pacote tur-1, já são edições.", True),
    ("", "Türkiye Futbol Şampiyonası", "Süper Lig",
     "Campeonato turco entre os campeões das ligas de cidade (1924-1951); a TFF não conta os títulos como de campeão turco, "
     "mas o pacote tur-1 já tem essas edições, marcadas como não oficiais.", True),
    ("", "Millî Küme", "Süper Lig",
     "Liga nacional dos clubes de İstanbul, Ankara e İzmir (1937-1950); a TFF não conta os títulos como de campeão turco, "
     "mas o pacote tur-1 já tem essas edições, marcadas como não oficiais.", True),
],
    # Europa, bloco 3 (24/12/2026)
    "SWE": [
    ("", "Svenska Mästerskapet", "Allsvenskan",
     "Copa em mata-mata que deu o título de campeão sueco de 1896 a 1925; a SvFF conta os vencedores como campeões suecos. "
     "No pacote swe-1, já são edições.", True),
],
    "SCO": [
    ("", "Scottish Football League Division One", "Scottish Premiership",
     "1ª divisão escocesa de 1890 a 1975. Não houve unificação formal, mas os títulos são contados juntos como campeonato "
     "escocês, e o pacote sco-1 já os tem como edições.", True),
    ("", "Scottish Football League Premier Division", "Scottish Premiership",
     "1ª divisão escocesa de 1975-76 a 1997-98, antes da SPL. Não houve unificação formal, mas os títulos contam como "
     "campeonato escocês, e o pacote sco-1 já os tem como edições.", True),
],
    "ROU": [
    ("", "Campionatul Național (1921-1932)", "SuperLiga",
     "Fase final em mata-mata entre os campeões regionais que deu o título romeno de 1921-22 a 1931-32; os vencedores estão "
     "na lista de campeões da Romênia. No pacote rou-1, já são edições.", True),
    ("", "Campionatul de Fotbal al României (1909-1921)", "SuperLiga",
     "Torneios de Bucareste e Ploiești de 1909-10 a 1920-21, cujos vencedores estão na lista de campeões romenos (como a FRF "
     "conta 1919-20 e 1920-21 está a confirmar). No pacote rou-1, já são edições.", True),
],
    "BUL": [
    ("", "Darzhavno parvenstvo", "Parva profesionalna futbolna liga",
     "Mata-mata entre os campeões regionais que deu o título búlgaro de 1924-25 a 1936-37 e de 1940-41 a 1946; os vencedores "
     "contam como campeões da Bulgária. No pacote bul-1, já são edições.", True),
    ("", "Natsionalna futbolna diviziya", "Parva profesionalna futbolna liga",
     "Liga de 10 clubes que deu o título búlgaro de 1937-38 a 1939-40, no lugar do mata-mata. No pacote bul-1, já são "
     "edições.", True),
    ("", "Republikansko parvenstvo", "Parva profesionalna futbolna liga",
     "Continuação do mata-mata do campeonato estatal depois da república de 1946, que deu o título búlgaro em 1947 e 1948. "
     "No pacote bul-1, já são edições.", True),
    ("", "Tsarska kupa", "Kupa na Bulgaria",
     "Copa nacional de 1938 a 1942; a BFU conta os vencedores como da Copa da Bulgária e a considera a origem dela.", False),
    ("", "Kupa na Savetskata armiya", "Kupa na Bulgaria",
     "Copa principal da Bulgária de 1945-46 a 1981-82, edições que a BFU conta como Copa da Bulgária; de 1982-83 a 1989-90 "
     "foi copa secundária, sem reconhecimento.", False),
],
    "ISR": [
    ("", "Ligat Eretz Yisrael", "Ligat ha'Al",
     "Liga do Mandato Britânico da Palestina (EIFA, depois IFA) de 1931-32 a 1947-48; a IFA conta os títulos dela no "
     "campeonato israelense.", False),
    ("", "Ligat HaHerum", "Ligat Eretz Yisrael",
     "Torneio de emergência da federação (fevereiro a abril de 1948, só clubes de Tel Aviv e arredores) no lugar da "
     "temporada 1947-48, abandonada pela guerra; também abandonado, sem campeão (he.wikipedia e RSSSF).", False),
],
    "AUT": [
    ("", "Gauliga Ostmark", "Bundesliga",
     "Liga da Áustria anexada (Donau-Alpenland desde 1941) de 1938-39 a 1943-44, no sistema alemão; o ÖFB conta os campeões "
     "como campeões austríacos, sem decisão formal. No pacote aut-1, já são edições.", True),
],
    "CRO": [
    ("", "Amatersko prvenstvo SR Hrvatske", "Hrvatska republička nogometna liga",
     "Campeonato da República da Croácia de 1968-69 a 1972-73, entre os campeões das zonas, nos anos sem liga da "
     "república; a Wikipédia croata o põe na série dos campeões da liga da república.", False),
],
    "CYP": [
    ("", "Protathlima Entaxis STOK", "Protathlimata Topikon Omospondion STOK",
     "Mata-mata de acesso entre os primeiros das ligas das federações locais: é a fase final do 5º nível, e os vencedores "
     "sobem à D' Katigoria (1986-2015) e à Epilekti STOK (desde 2016).", False),
],
    # Europa, bloco 4 (24/12/2026)
    "YUG": [
    ("", "Prvenstvo Jugoslavije 1945", "Prva savezna liga",
     "Torneio de setembro de 1945 entre as seleções das seis repúblicas, da Voivodina e do Exército; a RSSSF o põe em nota na "
     "lista de campeões iugoslavos e o pacote yug-1 o tem como edição de 1945. Não é título de clube.", True),
    ("", "Prvenstvo Srbije 1945-46", "Prva savezna liga",
     "Campeonato da Sérvia de 1945-46, qualificatória de uma fase nacional que nunca foi jogada; a federação sérvia "
     "reconheceu o título em maio de 2019, e o pacote yug-1 o conta como edição do campeonato iugoslavo.", True),
],
    "FIN": [
    ("", "Mestaruussarja", "Veikkausliiga",
     "1ª divisão finlandesa de 1930 a 1989. Não houve unificação formal, mas o SPL e a RSSSF contam os títulos numa lista só, "
     "e o pacote fin-1 já os tem como edições.", True),
    ("", "Jalkapallon SM-kilpailu (cup)", "Veikkausliiga",
     "Campeonato finlandês do SPL decidido em mata-mata (1908-1929, 1940 e 1942); os vencedores são campeões finlandeses na "
     "lista do SPL. No pacote fin-1, já são edições.", True),
    ("", "Jalkapallon SM-kilpailu (1945-1948)", "Veikkausliiga",
     "Fase final entre os clubes do SPL e do TUL que deu o título finlandês de 1945 a 1948. No pacote fin-1, já são edições.", True),
],
    "LVA": [
    ("", "Latvijas čempionāts futbolā", "Virslīga",
     "Campeonato letão da LFS de 1921 a 1926, antes da Virslīga; a RSSSF conta os títulos de 1922 a 1926 na lista de "
     "campeões. No pacote lva-1, já são edições.", True),
],
    "BIH": [
    ("", "Prva liga NS BiH", "Premijer liga Bosne i Hercegovine",
     "Liga da NS BiH, a federação reconhecida pela FIFA (1996) e pela UEFA (1998), de 1994-95 a 1999-2000; os títulos contam "
     "como nacionais. No pacote bih-1, já são edições.", True),
    ("", "Doigravanje za prvaka Bosne i Hercegovine", "Premijer liga Bosne i Hercegovine",
     "Play-off do título entre os primeiros da NS BiH e da Herceg-Bosna em 1997-98 e 1999-2000; deu o título nacional e as "
     "vagas da UEFA. No pacote bih-1, já faz parte dessas edições.", True),
],
    "RUS": [
    ("", "Kubok PFL", "Vtoraya liga Divizion A",
     "Turno único entre os vencedores das zonas da 2ª divisão (2003-2010), da PFL, para apontar o vencedor geral do 3º nível; "
     "é uma fase final da divisão, não uma copa à parte.", False),
],
    # Europa, bloco 5 (24/12/2026)
    "EST": [
    ("", "Eesti meistrivõistlused jalgpallis (1921-1940)", "Meistriliiga",
     "Campeonato estoniano da EJL de 1921 a 1940, antes da ocupação soviética. Não houve unificação formal, mas a RSSSF conta "
     "os títulos na mesma lista de campeões da Estônia, e o pacote est-1 já os tem como edições.", True),
],
    "LTU": [
    ("", "Lietuvos futbolo pirmenybės", "A lyga",
     "Campeonato lituano de 1922 a 1943. Não houve unificação formal, mas a RSSSF conta os títulos de 1922 a 1940 como da "
     "Lituânia, e o pacote ltu-1 já tem essas edições (até 1938-39).", True),
    ("", "Lietuvos futbolo lyga (1990)", "A lyga",
     "Campeonato lituano de 1990, o primeiro fora da liga soviética; a RSSSF o conta entre os títulos da Lituânia "
     "independente, e o pacote ltu-1 o tem como edição.", True),
    ("KU", "Kauno apygardos pirmenybės", "Lietuvos futbolo pirmenybės",
     "Grupo regional da apygarda de Kaunas no campeonato lituano (1924-1930): o campeão ia ao torneio final do título.", False, ""),
    ("KL", "Klaipėdos apygardos pirmenybės", "Lietuvos futbolo pirmenybės",
     "Grupo regional da apygarda de Klaipėda no campeonato lituano (1924-1930): o campeão ia ao torneio final do título.", False, ""),
    ("SA", "Šiaulių apygardos pirmenybės", "Lietuvos futbolo pirmenybės",
     "Grupo regional da apygarda de Šiauliai no campeonato lituano (1925-1930): o campeão ia ao torneio final do título.", False, ""),
],
    # Oceania (etapa 3, 25/12/2026): as formas antigas do campeonato neozelandês, que a NZF conta numa lista só de campeões
    "NZL": [
    ("", "National Soccer League", "New Zealand National League",
     "Campeonato nacional de 1970 a 1992; a NZF põe os campeões numa lista só com os da National League, sem unificação "
     "formal, e o pacote nzl-1 já tem essas edições.", True),
    ("", "Superclub League", "New Zealand National League",
     "Campeonato nacional de 1993 a 1995 (campeão pelo mata-mata), na lista única de campeões da NZF; edições do pacote nzl-1.",
     True),
    ("", "National Summer Soccer League", "New Zealand National League",
     "Campeonato nacional de verão de 1996 a 1997-98, na lista única de campeões da NZF; edições do pacote nzl-1.", True),
    ("", "New Zealand Island Soccer Leagues", "New Zealand National League",
     "Campeonato nacional de 1999 (as ligas das duas ilhas como grupos, mais a final), na lista única de campeões da NZF; "
     "edição do pacote nzl-1.", True),
    ("", "National Club Championship", "New Zealand National League",
     "Campeonato nacional de 2000 a 2003 (também chamado National Soccer League), na lista única de campeões da NZF; "
     "edições do pacote nzl-1.", True),
    ("", "New Zealand Football Championship", "New Zealand National League",
     "Campeonato nacional de franquias de 2004-05 a 2020-21 (campeão pela Grand Final), na lista única de campeões da NZF; "
     "edições do pacote nzl-1.", True),
],
    "SOL": [
    ("", "Solomon Islands National Club Championship", "Solomon Islands S-League",
     "Campeonato nacional de 2000 a 2009-10, antes da S-League; a RSSSF dá uma lista só de campeões nacionais e o pacote "
     "sol-1 junta as duas (decisão do Guilherme de 25/11/2026).", True),
],
    "NCL": [
    ("", "Division d'Honneur de Grande Terre", "Super Ligue",
     "1ª fase do campeonato da Nova Caledônia de 2002 a 2011: os primeiros iam ao playoff do título com o campeão das ilhas "
     "(formato da ncl-1, decisão do Guilherme de 24/11/2026); no pacote ncl-1 é fase das edições.", True),
    ("ILE", "Championnat des Îles", "Promotion d'Honneur",
     "Grupo das ilhas (Lifou, Maré, Ouvéa) no 2º nível desde 2012: o vencedor vai ao acesso à Super Ligue; o pacote ncl-2 o "
     "tem como grupo. De 2001 a 2011 dava a vaga das ilhas na fase nacional do título.", True, ""),
],
    "SAM": [
    ("", "ANZ Cup", "Samoa National League",
     "A edição de 2003 deu o título samoano desse ano (RSSSF, Wikipédia; o pacote sam-1 a conta como a edição de 2003); a de "
     "2002 foi um torneio à parte dos clubes da Premier League, sem título.", True),
],
    # CONCACAF, bloco 1 (25/12/2026): as antecessoras que os pacotes já contam no campeonato nacional
    "MEX": [
    ("", "Primera Fuerza", "Liga MX",
     "Campeonato mexicano da era amadora (1902-03 a 1942-43), a liga da Cidade do México e arredores; sem unificação oficial "
     "com a Liga Mayor de 1943, mas a RSSSF põe as duas na mesma lista de campeões e o pacote mex-1 já tem essas edições "
     "(decisão de 23/11/2026).", True),
    ("", "Liga Nacional (1920-1922)", "Liga MX",
     "Liga paralela à Liga Mexicana em 1920-21 e 1921-22, reunificada na Primera Fuerza de 1922-23; a RSSSF e o pacote mex-1 "
     "contam os dois campeões de cada ano.", True),
],
    "USA": [
    ("", "North American Soccer League (1968-1984)", "Major League Soccer",
     "1ª divisão dos EUA e do Canadá de 1968 a 1984; sem unificação oficial com a MLS, mas a lista Division I da RSSSF a conta "
     "e o pacote usa-1 já tem essas edições.", True),
    ("", "United Soccer Association", "Major League Soccer",
     "Uma das duas 1ªs divisões de 1967, sancionada pela US Soccer e pela FIFA, fundida na NASL em 1968; a lista Division I da "
     "RSSSF e o pacote usa-1 contam a edição de 1967.", True),
    ("", "National Professional Soccer League", "Major League Soccer",
     "A outra 1ª divisão de 1967, sem sanção (pirata), fundida na NASL em 1968; a RSSSF e o pacote usa-1 contam a edição de "
     "1967.", True),
    ("", "American Soccer League (1921-1933)", "Major League Soccer",
     "A ASL de 1921-22 a 1932-33, a primeira liga profissional do país e o topo de fato da época; sem unificação oficial, a "
     "lista Division I da RSSSF e o pacote usa-1 a contam como 1ª divisão.", True),
],
    "CAN": [
    ("", "Canadian Professional Soccer League", "Canadian Premier League",
     "Liga profissional nacional de 1983, de temporada única; sem unificação oficial com a CPL, a RSSSF e o pacote can-1 a "
     "contam como 1ª divisão canadense.", True),
    ("", "Canadian Soccer League (1987-1992)", "Canadian Premier League",
     "Liga nacional de 1ª divisão de 1987 a 1992; sem unificação oficial com a CPL, a RSSSF e o pacote can-1 a contam no "
     "campeonato canadense.", True),
],
    "PAN": [
    ("", "LINFUNA", "Liga Panameña de Fútbol",
     "Liga paralela do racha de 1994 a 1996, com aval da federação e reconhecida pela FIFA na época; a RSSSF soma os títulos "
     "no campeonato panamenho, e o pacote pan-1 tem as edições de 1994-95 e 1995-96.", True),
],
    "CRC": [
    ("", "Campeonato de Asofútbol", "Primera División de Costa Rica",
     "Campeonato de 1961 da Asofútbol, rival da federação naquele ano; a UNAFUT e a RSSSF contam os dois campeonatos de 1961 "
     "como títulos da Primera División (o da federação reconhecido em 2003), e o pacote crc-1 tem a edição.", True),
],
    "HAI": [
    ("", "Coupe Vincent", "Ligue Haïtienne",
     "Campeonato nacional de 1932-33 a 1971, entre os campeões das ligas regionais (FHF); sem unificação oficial com a liga "
     "nacional de 1987-88, mas a RSSSF a põe sob Championnat National e o pacote hai-1 junta as duas.", True),
],
    # CONCACAF, bloco 2 (26/12/2026): antecessoras que os pacotes contam e fases classificatórias do título
    "SLV": [
    ("", "Campeonato de la Zona Central", "Primera División de Fútbol Profesional de El Salvador",
     "Campeonato da zona central que, de 1926 a 1946, mandava o seu campeão ao campeonato nacional entre os campeões das "
     "zonas; é fase classificatória do título que a RSSSF e o pacote slv-1 contam (os títulos só da zona não contam).", False),
    ("", "Campeonato de la Zona Occidental", "Primera División de Fútbol Profesional de El Salvador",
     "Campeonato da zona ocidental que, de 1926 a 1946, mandava o seu campeão ao campeonato nacional entre os campeões das "
     "zonas; é fase classificatória do título que a RSSSF e o pacote slv-1 contam.", False),
    ("", "Campeonato de la Zona Oriental", "Primera División de Fútbol Profesional de El Salvador",
     "Campeonato da zona oriental que, de 1926 a 1946, mandava o seu campeão ao campeonato nacional entre os campeões das "
     "zonas; é fase classificatória do título que a RSSSF e o pacote slv-1 contam.", False),
],
    "BLZ": [
    ("", "FFB Top League", "Premier League of Belize",
     "Torneio da FFB em 2021-22, no lugar da Premier League of Belize, suspensa nessa temporada; a RSSSF e o pacote blz-1 "
     "contam os dois títulos (Opening 2021 e Closing 2022) como da liga nacional.", True),
],
    "DOM": [
    ("", "Liga Mayor", "Liga Dominicana de Fútbol",
     "1º nível da FEDOFUTBOL de 2001-02 a 2014, antes da LDF; sem unificação oficial, a RSSSF e o pacote dom-1 contam os "
     "títulos dela no mesmo campeonato.", True),
    ("", "Campeonato Nacional de Fútbol", "Liga Dominicana de Fútbol",
     "Campeonato nacional da FEDOFUTBOL; os títulos de 1970 a 2000-01, de 2005 e de 2006, quando era o 1º nível, estão na "
     "lista da RSSSF e no pacote dom-1 como do mesmo campeonato.", True),
],
    "PUR": [
    ("", "Torneo Nacional Superior", "Liga Puerto Rico Pro",
     "Liga oficial da FPF de 1911 a 2001-02; a RSSSF e o pacote pur-1 contam os títulos dela no mesmo campeonato.", True),
    ("", "Campeonato Nacional de Fútbol", "Liga Puerto Rico Pro",
     "Campeonato da FPF de 2005 a 2007 (em 2006 e 2007, a fase final da LMFN, que a FPF reconhecia); a RSSSF e o pacote "
     "pur-1 contam esses títulos no mesmo campeonato.", True),
    ("", "Puerto Rico Soccer League", "Liga Puerto Rico Pro",
     "Liga profissional reconhecida pela FPF; os títulos de 2008 a 2011 e de 2016 estão na lista da RSSSF e no pacote pur-1 "
     "como do mesmo campeonato.", True),
    ("", "Liga Nacional de Fútbol de Puerto Rico", "Liga Puerto Rico Pro",
     "Liga da FPF; os títulos de 2012 a 2015, quando era o 1º nível (anos sem PRSL), estão na lista da RSSSF e no pacote "
     "pur-1 como do mesmo campeonato.", True),
],
    "TRI": [
    ("POS", "Port of Spain Football League", "TT Premier Football League",
     "Liga da TAFA em Port of Spain, tida como o campeonato do país de 1908 a 1973; sem unificação oficial, a RSSSF e o "
     "pacote tri-1 contam os títulos dela no mesmo campeonato.", True, ""),
    ("", "National League", "TT Premier Football League",
     "Liga nacional amadora da TTFA, o topo de 1974 a 1995; a RSSSF e o pacote tri-1 contam os títulos dela no mesmo "
     "campeonato.", True),
    ("", "Semi-Professional League", "TT Premier Football League",
     "Topo nacional de 1996 a 1998 (de 1999 a 2001, a liga de acesso); a RSSSF e o pacote tri-1 contam os títulos de 1996 a "
     "1998 no mesmo campeonato.", True),
],
    "GUY": [
    ("", "Champions of Champions", "GFF Elite League",
     "Torneio entre os campeões das ligas regionais, o título nacional até 1992; a RSSSF e o pacote guy-1 contam os títulos "
     "dele no mesmo campeonato.", True),
    ("", "Carib League", "GFF Elite League",
     "Campeonato nacional de clubes de 1994-95 a 1997; a RSSSF e o pacote guy-1 contam os títulos dele no mesmo "
     "campeonato.", True),
    ("", "NBIC Championship", "GFF Elite League",
     "Torneio nacional de 1998-99 entre os melhores das ligas regionais; a RSSSF e o pacote guy-1 contam o título de 1998 "
     "no mesmo campeonato.", True),
    ("", "GFF National Super League", "GFF Elite League",
     "Liga nacional da GFF de 2000 a 2013-14, antes da Elite League; a RSSSF e o pacote guy-1 contam os títulos dela no "
     "mesmo campeonato.", True),
],
    "BAH": [
    ("NP", "New Providence Football League", "BFA Senior League",
     "Liga da ilha de New Providence: de 1990-91 a 2007, a fase classificatória da final nacional da BFA, e em 2008-09 "
     "renomeada BFA Senior League (RSSSF); os títulos da ilha de 1954 a 1990 não estão no pacote bah-1.", False, ""),
    ("GBA", "Grand Bahama Football League", "BFA Senior League",
     "Liga da ilha de Grand Bahama que, de 1991-92 a 2007, mandava o seu campeão à final nacional da BFA contra o de New "
     "Providence; é fase classificatória do título que a RSSSF e o pacote bah-1 contam.", False, ""),
    ("ABA", "Abaco Football League", "BFA Senior League",
     "Liga da ilha de Abaco cujo campeão foi ao campeonato nacional da BFA em 2005-06 (RSSSF); fase classificatória do "
     "título nacional nessa época.", False, ""),
],
    "VIR": [
    ("STX", "St. Croix Soccer League", "U.S. Virgin Islands Premier League",
     "Liga da ilha de Saint Croix que, desde 1997-98, manda os 2 primeiros ao quadrangular final da USVISA, que dá o título "
     "nacional; é fase classificatória do título (o pacote vir-1 conta só a fase final).", False, ""),
    ("STT", "St. Thomas and St. John Soccer League", "U.S. Virgin Islands Premier League",
     "Liga das ilhas de Saint Thomas e Saint John que, desde 1997-98, manda os 2 primeiros ao quadrangular final da USVISA, "
     "que dá o título nacional; é fase classificatória do título (o pacote vir-1 conta só a fase final).", False, ""),
],
    "AIA": [
    ("", "AFL Champions League", "AFA Senior Male League",
     "Playoff pós-temporada dos 5 primeiros da liga da AFA; em 2020 e 2022 decidiu o título nacional, que o pacote aia-1 "
     "conta como fase da temporada.", True),
],
    "MTQ": [
    ("FDF", "Championnat de la Ville", "Régional 1",
     "Campeonato dos clubes de Fort-de-France: de 1919 a 1922 foi o próprio título da Martinica e, de 1923 a 1945, a fase "
     "classificatória da final da ilha; a RSSSF e o pacote mtq-1 contam esses títulos no mesmo campeonato.", True, ""),
    ("", "Championnat de la Commune", "Régional 1",
     "Campeonato dos clubes de fora de Fort-de-France que, de 1923 a 1945, mandava o seu campeão à final da Martinica; é "
     "fase classificatória do título, que a RSSSF e o pacote mtq-1 contam só pela final.", False),
],
    # revisão das dúvidas do bloco 2 (26/12/2026)
    "SUR": [
    ("", "SVB Hoofdklasse", "Suriname Major League",
     "Liga da S.V.B. que foi o topo do Suriname de 1923/24 a 2023, antes da Suriname Major League; sem unificação formal, "
     "mas o pacote sur-1 conta os títulos dela no mesmo campeonato, como a RSSSF (desde 2024 a SVB Eerste Divisie segue "
     "no 2º nível, em linha própria).", True),
],
    "LCA": [
    ("", "SLFA President's Cup", "SLFA First Division",
     "Torneio aberto aos 2 primeiros de 19 distritos cuja edição de 2015 foi o título nacional (RSSSF e o pacote lca-1); "
     "as de 2016 e 2018 não deram título.", True),
],
    # AFC, bloco 1 (26/12/2026): antecessoras que os pacotes contam no campeonato nacional
    "KSA": [
    ("", "His Majesty's League", "Saudi Pro League",
     "Campeonato nacional da era amadora (1957/58 a 1973/74), fase final em Riad entre os campeões das regiões; a SAFF "
     "reclassificou essas edições como títulos de liga em 2025 (antes contavam como King's Cup), e o pacote ksa-1 as conta.", True),
    ("", "Saudi Categorization League", "Saudi Pro League",
     "Edição única de 1974/75, entre os 16 melhores das ligas regionais, que formou a liga nacional de 1975/76; a SAFF conta "
     "o título como campeonato saudita (lista oficial de 2025), e o pacote ksa-1 também.", True),
],
    "JPN": [
    ("", "Japan Soccer League", "J1 League",
     "Liga de clubes de empresa que foi o topo do Japão de 1965 a 1991/92, antes da J.League; sem unificação oficial, mas a "
     "RSSSF e a Wikipédia põem os campeões dela na lista japonesa, e o pacote jpn-1 os conta.", True),
],
    "IRN": [
    ("", "Local League", "Persian Gulf Pro League",
     "Primeira liga nacional de clubes do Irã (1970/71 e 1971/72), com fase regional e final em Teerã; a RSSSF e a "
     "Wikipédia contam os títulos no campeonato iraniano, e o pacote irn-1 também.", True),
    ("", "Takht Jamshid Cup", "Persian Gulf Pro League",
     "Liga nacional da federação de 1973/74 a 1977/78 (a de 1978/79 parou na revolução); a RSSSF, a Wikipédia e o pacote "
     "irn-1 contam os títulos no campeonato iraniano.", True),
    ("", "Qods League", "Persian Gulf Pro League",
     "Liga nacional de clubes de uma temporada só (1989/90); a RSSSF, a Wikipédia e o pacote irn-1 contam o título no "
     "campeonato iraniano.", True),
],
    # revisão das dúvidas do bloco 1 da AFC (26/12/2026)
    "AFC": [
    ("", "AFC President's Cup", "AFC Challenge League",
     "Os títulos de 2005 a 2014 contam como da AFC Challenge League: a AFC passou os dados da President's Cup a ela "
     "(Comitê de Competições, 24/05/2024).", False),
],
    # AFC, bloco 2 (29/12/2026): antecessoras que os pacotes contam no campeonato nacional
    "AUS": [
    ("", "National Soccer League", "A-League Men",
     "Liga nacional australiana de 1977 a 2003/04, antecessora da A-League; sem unificação oficial da Football Australia, "
     "mas o pacote aus-1 conta as duas como o mesmo campeonato (campeão = vencedor da Grand Final desde 1984).", True),
],
    "CHN": [
    ("", "Chinese Jia-A League", "Chinese Super League",
     "1ª divisão da China de 1987 a 2003, que em 2004 virou a Super League; a lista de campeões e o pacote chn-1 a contam "
     "como o mesmo campeonato.", True),
    ("", "Chinese National Football League", "Chinese Super League",
     "Campeonato nacional da CFA de 1951 a 1986, da era amadora; a lista de campeões e o pacote chn-1 o contam como o mesmo "
     "campeonato da China.", True),
],
    "SGP": [
    ("", "FAS Premier League", "Singapore Premier League",
     "1ª divisão semiprofissional da FAS de 1988 a 1995, antes da S.League; o pacote sgp-1 e a RSSSF a tratam como o mesmo "
     "campeonato de Singapura.", True),
],
    "IDN": [
    ("", "Liga Indonesia Premier Division", "Super League",
     "A Divisi Utama, 1ª divisão de 1994/95 a 2007; o pacote idn-1 e a RSSSF a contam como o mesmo campeonato indonésio que a "
     "Indonesia Super League, a Liga 1 e a Super League.", True),
    ("", "Galatama", "Super League",
     "Liga semiprofissional da PSSI de 1979/80 a 1993/94; o pacote idn-1 e a RSSSF a contam como o mesmo campeonato "
     "indonésio (a Perserikatan, que corria em paralelo, fica de fora da contagem).", True),
],
    # AFC, bloco 3 (29/12/2026): antecessoras que os pacotes contam no campeonato nacional
    "IND": [
    ("", "National Football League", "Indian Super League",
     "Liga nacional da AIFF de 1996/97 a 2006/07, a primeira liga do país. Não houve unificação oficial, mas o pacote "
     "ind-1 conta as 11 edições dela no Campeonato Indiano.", True),
],
    "BAN": [
    ("DHA", "Dhaka Premier Division League", "Bangladesh Football League",
     "Liga de Dhaka que foi o 1º nível do país de 1993 a 2004-05. A contagem oficial de 69 títulos e o pacote ban-1 "
     "somam essas edições ao campeonato bengali.", True, ""),
],
    "PAK": [
    ("", "National Football Championship", "Pakistan Premier League",
     "Campeonato nacional em sede única de 1948 a 2003, antes da liga. O pacote pak-1 conta as 49 edições da RSSSF "
     "como parte 2 do Campeonato Paquistanês, inclusive as 4 que a PFF não reconhece. Não há unificação oficial da "
     "PFF.", True),
],
    "AFG": [
    ("", "Afghan Premier League", "Afghanistan Champions League",
     "Liga de franquias da AFF de 2012 a 2020, antecessora da Champions League. O pacote afg-1 e a lista da RSSSF "
     "contam as 9 edições dela no campeonato afegão.", True),
],
    "MYA": [
    ("", "Myanmar Premier League", "M League",
     "Liga dos clubes de Yangon que foi o 1º nível de 1995/96 a 2008/09, antes da MNL. O pacote mya-1 e a RSSSF a "
     "contam como o mesmo Campeonato Birmanês.", True),
],
    "BRU": [
    ("", "Brunei National Championship", "Brunei Super League",
     "Playoff entre os campeões dos quatro distritos, da BAFA, de 1984 a 1993, que dava o título do país. O pacote "
     "bru-1 e a RSSSF contam os campeões dele no Campeonato Bruneano.", True),
    ("", "Brunei Premier League", "Brunei Super League",
     "O 1º nível do Brunei de 2002 a 2011 (B-League e Premier League), que o pacote bru-1 conta como edições do "
     "campeonato bruneano; o 2º nível de 2014 a 2018/19 está na Brunei Premier League 2.", True),
],
    "TPE": [
    ("", "Enterprise Football League", "Taiwan Football Premier League",
     "National Football League e depois Enterprise Football League, da CTFA, o topo de 1983 a 2008. O pacote tpe-1 e a"
     " lista de campeões da RSSSF a contam como o mesmo campeonato. Não há unificação oficial.", True),
    ("", "Intercity Football League", "Taiwan Football Premier League",
     "Liga da CTFA que foi o topo de 2009 a 2015/16 (City A-League e National Urban League), antes da TFPL. O pacote "
     "tpe-1 e a RSSSF contam essas edições no campeonato. As de 2007 e 2008, jogadas ao lado da Enterprise, ficam de "
     "fora.", True),
],
    "MNG": [
    ("", "Mongolian National Championship", "Mongolian National Premier League",
     "Campeonato nacional em mata-mata de 1955 a 1995, antes da MFF League. O pacote mng-1 e a RSSSF contam os "
     "campeões dele no mesmo campeonato mongol.", True),
],
    "PRK": [
    ("", "Highest Class Football League", "DPR Korea Premier Football League",
     "Liga de pontos corridos da DPR Korea FA de 2010 a 2017, antes da Premier Football League. O pacote prk-1 e a "
     "RSSSF a contam como o mesmo campeonato norte-coreano.", True),
    ("", "Technical Innovation Contest", "DPR Korea Premier Football League",
     "Campeonato da era amadora da DPR Korea FA. O pacote prk-1 e a RSSSF contam os campeões dele de 1985 a 2009 no "
     "campeonato norte-coreano. 1984 e as edições anteriores ficam de fora.", True),
],
    # CAF, bloco 1 (29/12/2026): antecessoras que os pacotes contam no campeonato nacional
    "MAR": [
    ("", "Championnat du Maroc (LMFA)", "Botola Pro",
     "É o campeonato do Marrocos da era colonial (USFSA/FMSA de 1915/16 a 1921/22 e LMFA até 1954/55), cujos 39 "
     "títulos a FRMF conta no palmarès desde 1916 (porta-voz da FRMF, TelQuel 20/05/2015), como a RSSSF e o pacote "
     "mar-1.", True),
],
    "TUN": [
    ("", "Championnat de Tunisie (LTFA)", "Ligue Professionnelle 1",
     "É o campeonato da Tunísia da LTFA (1921/22 a 1954/55), cujos títulos entram na contagem oficial usada no país (o"
     " 34º título do Espérance em 2024/25 só fecha com o de 1941/42), na RSSSF, na Wikipédia e no pacote tun-1.", True),
    ("", "Championnat de Tunisie (USFSA)", "Ligue Professionnelle 1",
     "É o campeonato da Tunísia do comitê da USFSA (1907 a 1920/21), que a Wikipédia e o pacote tun-1 contam como os "
     "primeiros títulos do campeonato tunisiano (a RSSSF conta só desde 1921).", True),
],
    "RSA": [
    ("", "National Soccer League", "South African Premiership",
     "É o campeonato sul-africano de 1985 a 1995: a RSSSF (55 títulos desde 1971), a imprensa e o pacote rsa-1 contam "
     "os títulos da NSL na mesma linha da PSL (decisão do Guilherme de 24/11).", True),
    ("", "National Professional Soccer League", "South African Premiership",
     "É o campeonato sul-africano de 1971 a 1984: a RSSSF, a imprensa e o pacote rsa-1 contam os títulos da NPSL na "
     "mesma linha da NSL e da PSL (decisão do Guilherme de 24/11).", True),
],
}

# turnos cujo pai não é a 1ª divisão da subdivisão (ou a 1ª nacional): (UF ou "", turno) -> nome do pai
PAI_DO_TURNO = {"BRA": {("RJ", "Taça Santos Dumont"): "Campeonato Carioca - Série A2", ("RJ", "Taça Corcovado"): "Campeonato Carioca - Série A2",
                        ("AM", "Taça FAF"): "Campeonato Amazonense - Série B"},
                "CHI": {("", "Torneo de Apertura de la Primera B de Chile"): "Primera B de Chile",
                        ("", "Torneo de Clausura de la Primera B de Chile"): "Primera B de Chile"},
                "UKR": {("", "Chempionat URSR (zona URSR klasu B i druhoi lihy)"): "Chempionat URSR"},
                "RUS": {("", "Pervenstvo RSFSR po futbolu sredi klubnykh komand"): "Pervenstvo RSFSR po futbolu sredi KFK"},
                "ARM": {("", "Haykakan KhSH futboli arrajnutyun (zona Armenii vtoroi nizshei ligi)"): "Haykakan KhSH futboli arrajnutyun"},
                "KAZ": {("", "Chempionat Kazakhskoi SSR (zona Kazakhstana klassa B i vtoroi ligi)"): "Chempionat Kazakhskoi SSR"},
                "MEX": {("", "Torneo Apertura (Liga de Expansión MX)"): "Liga de Expansión MX",
                        ("", "Torneo Clausura (Liga de Expansión MX)"): "Liga de Expansión MX"},
                "USA": {("", "Soccer Bowl"): "North American Soccer League (1968-1984)"},
                "HON": {("", "Torneo Apertura de la Liga de Ascenso de Honduras"): "Liga Nacional de Ascenso de Honduras",
                        ("", "Torneo Clausura de la Liga de Ascenso de Honduras"): "Liga Nacional de Ascenso de Honduras"},
                "SLV": {("", "Torneo Apertura de la Segunda División de El Salvador"): "Segunda División de El Salvador",
                        ("", "Torneo Clausura de la Segunda División de El Salvador"): "Segunda División de El Salvador"},
                # AFC, bloco 1 (26/12/2026)
                "KOR": {("", "National Semi-professional Football League spring season"): "National Semi-professional Football League",
                        ("", "National Semi-professional Football League autumn season"): "National Semi-professional Football League",
                        ("", "Korea National League championship playoff"): "Korea National League",
                        ("", "K5 League Championship"): "K5 League",
                        ("", "K3 League championship playoff"): "K3 League (2007-2019)"},
                # AFC, bloco 2 (29/12/2026)
                "AUS": {("", "NSL Premiership"): "National Soccer League"},
                "HKG": {("", "Hong Kong First Division Grand Final"): "Hong Kong First Division League"}}
