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


# ---------------------------------------------------------------------------------------------------------------
# Revisão a fundo do inventário (30/12/2026): achados INVU1, INVU2, INVS, INVF, INVA, INVC, INVO e INVR de
# docs/revisao/achados.csv e as decisões D-271 a D-284. As partes abaixo trocam as de mesmo (uf, filho) que já existiam
# (as linhas partidas pela D-271 viram parte do pacote nos anos dele); o resto são as escolhas à mão da ordem de
# importância (montar_inventario.py): a copa principal de cada país (D-274), a classe das internacionais (D-275), as
# marcas que a coleta pula (D-273) e a ordem do MUNDO (D-276).
REVISAO_PARTES = {
    "HUN": [
    ("", "Vidéki bajnokság (1924-1926)", "Nemzeti Bajnokság I",
     "Edições de 1924-25 e 1925-26 do campeonato do interior, que viraram o mata-mata nacional com os campeões de "
     "Budapeste; já no pacote hun-1 (fases Campeonato nacional e Final nacional).", True),
    ],
    "YUG": [
    ("", "Hrvatsko-slovenska liga (1939-1940)", "Prva savezna liga",
     "Grupo classificatório do campeonato iugoslavo de 1939-40, com clubes croatas e eslovenos (a edição de "
     "1939-40 da linha CRO Prvenstvo Banovine Hrvatske u nogometu): os 3 primeiros iam à fase final. Já no pacote "
     "yug-1 (grupo Hrvatsko-slovenačka Liga).", True),
    ("", "Srpska liga (1939-1940)", "Prva savezna liga",
     "Grupo classificatório do campeonato iugoslavo de 1939-40 (a edição de 1939-40 da linha SRB Srpska liga "
     "(1939-1944)): os 3 primeiros iam à fase final. Já no pacote yug-1 (grupo Srpska Liga).", True),
    ],
    "ISR": [
    ("", "Liga Leumit (1955-1999)", "Ligat ha'Al",
     "1ª divisão israelense de 1955-56 a 1998-99, contada pela IFA no mesmo campeonato israelense; já no pacote "
     "isr-1. A Liga Leumit de 2º nível, desde 1999-2000, é a linha Liga Leumit.", True),
    ("", "Liga Alef (1949-1955)", "Ligat ha'Al",
     "1ª divisão israelense de 1949-50 a 1954-55 (Israeli League em 1949-50), contada pela IFA no mesmo campeonato"
     " israelense; já no pacote isr-1. A Liga Alef desde 1955-56 é a linha Liga Alef.", True),
    ],
    "LVA": [
    ("", "Latvijas PSR futbola Augstākā līga (1991)", "Virslīga",
     "Liga da RSS da Letônia de 1991, contada como título letão (RSSSF); já no pacote lva-1.", True),
    ],
    "ITA": [
    ("", "Prima Divisione della CCI", "Serie A",
     "Campeonato paralelo da Confederazione Calcistica Italiana na cisão de 1921-22; a FIGC conta o título da Pro "
     "Vercelli como scudetto, ao lado do da Novese. Já no pacote ita-1 (edição 1921/22 (CCI)).", True),
    ("", "Girone Finale", "Serie A",
     "Fase final do campeonato italiano, que deu o título em várias edições até 1913 e em 1926-28; a FIGC conta "
     "esses títulos como scudetti. Já no pacote ita-1.", True),
    ("", "Finale della Lega Nord", "Serie A",
     "Final da Lega Nord da Prima Divisione de 1922 a 1926, que apontava o finalista do Norte para a Finale "
     "Nazionale. Já no pacote ita-1 (fase Liga Norte · Finais da Liga Norte).", True),
    ("", "Campionato Centro-Meridionale", "Serie A",
     "Seção Centro-Sul do campeonato italiano de 1912 a 1926; o campeão ia à Finale Nazionale. Já no pacote ita-1 "
     "(fases Torneio do Centro-Sul e Liga Sul).", True),
    ("", "Finale Nazionale", "Serie A",
     "Final entre o campeão do Norte e o do Centro-Sul, que deu o título de 1913-14 a 1925-26; a FIGC conta os "
     "títulos. Já no pacote ita-1 (fase Final nacional).", True),
    ("", "Campionato Federale di Prima Categoria", "Serie A",
     "Só a edição paralela de 1908, aberta a estrangeiros (Juventus), com o título anulado pela FIGC. O torneio de"
     " mesmo nome de 1909 é a edição oficial (Pro Vercelli), já no pacote ita-1.", False),
    ("", "Campionato Italiano di Prima Categoria", "Serie A",
     "Só a edição paralela de 1909, só com italianos (Juventus), renegada pela federação. O torneio de mesmo nome "
     "de 1908 é a edição oficial (Pro Vercelli), já no pacote ita-1.", False),
    ],
    "DEN": [
    ("", "Provinsmesterskabsturneringen", "Landsfodboldturneringen",
     "Fase provincial do campeonato dinamarquês: de 1913 a 1927 já está no pacote den-1 (fase Torneio provincial);"
     " as edições de 1928 a 1931, torneio à parte e sem vaga, não estão.", True),
    ],
    "SWE": [
    ("", "Allsvenskan play-off", "Allsvenskan",
     "Play-off do título da Allsvenskan de 1982 a 1990; já no pacote swe-1 (fases Play-off).", True),
    ("", "Mästerskapsserien", "Allsvenskan",
     "Grupo do título da Allsvenskan em 1991 e 1992; já no pacote swe-1 (edições 'Allsvenskan e "
     "Mästerskapsserien').", True),
    ],
    "LTU": [
    ("KU", "Kauno apygardos pirmenybės", "Lietuvos futbolo pirmenybės",
     "Grupo regional da apygarda de Kaunas no campeonato lituano (1924-1930): o campeão ia ao torneio final do "
     "título. Já no pacote ltu-1 (fases Fase regional e Final regional).", True, ""),
    ("KL", "Klaipėdos apygardos pirmenybės", "Lietuvos futbolo pirmenybės",
     "Grupo regional da apygarda de Klaipėda no campeonato lituano (1924-1930): o campeão ia ao torneio final do "
     "título. Já no pacote ltu-1 (fases Fase regional e Final regional).", True, ""),
    ("SA", "Šiaulių apygardos pirmenybės", "Lietuvos futbolo pirmenybės",
     "Grupo regional da apygarda de Šiauliai no campeonato lituano (1925-1930): o campeão ia ao torneio final do "
     "título. Já no pacote ltu-1 (fases Fase regional e Final regional).", True, ""),
    ],
    "RUS": [
    ("", "Pervenstvo RSFSR po futbolu sredi klubnykh komand", "Pervenstvo RSFSR po futbolu sredi KFK",
     "Título de campeão da RSFSR dos clubes de mestres, disputado nas zonas russas da liga soviética (linhas URS "
     "Pervaya liga SSSR e Vtoraya liga SSSR) e num torneio final. Os jogos das zonas ficam no pacote dessas linhas"
     " URS. O pacote do pai só leva o título (e o torneio final). Fica ligado ao campeonato da república, que deu "
     "o título em 1948-1959 e correu à parte, num nível abaixo, em 1976-1991.", False),
    ],
    "ARM": [
    ("", "Haykakan KhSH futboli arrajnutyun (zona Armenii vtoroi nizshei ligi)", "Haykakan KhSH futboli arrajnutyun",
     "Título de campeão da RSS da Armênia dado ao primeiro da II Zona (só clubes armênios) da Vtoraya nizshaya "
     "liga soviética em 1990 e 1991. Os jogos ficam no pacote da linha URS Vtoraya nizshaya liga SSSR, e o pacote "
     "do pai só leva o título.", False),
    ],
    "KAZ": [
    ("", "Chempionat Kazakhskoi SSR (zona Kazakhstana klassa B i vtoroi ligi)", "Chempionat Kazakhskoi SSR",
     "Título de campeão da RSS do Cazaquistão dado ao primeiro da zona cazaque da liga soviética (Classe B em "
     "1968-1970 e zona 8 da Segunda Liga em 1982-1991). Os jogos ficam no pacote das linhas URS Pervaya liga SSSR "
     "e Vtoraya liga SSSR, e o pacote do pai só leva o título.", False),
    ],
    "FIN": [
    ("", "Mestaruussarja", "Jalkapalloliiga",
     "1ª divisão finlandesa de 1930 a 1989. Não houve unificação formal, mas o SPL e a RSSSF contam os títulos "
     "numa lista só, e o pacote fin-1 já os tem como edições.", True),
    ("", "Jalkapallon SM-kilpailu (cup)", "Jalkapalloliiga",
     "Campeonato finlandês do SPL decidido em mata-mata (1908-1929, 1940 e 1942); os vencedores são campeões "
     "finlandeses na lista do SPL. No pacote fin-1, já são edições.", True),
    ("", "Jalkapallon SM-kilpailu (1945-1948)", "Jalkapalloliiga",
     "Fase final entre os clubes do SPL e do TUL que deu o título finlandês de 1945 a 1947; em 1948 o título saiu "
     "de uma liga única de outono com os clubes das duas (RSSSF). No pacote fin-1, já são edições.", True),
    ],
    "PER": [
    ("", "Copa Federación", "Supercopa Peruana",
     "II edição da Supercopa Peruana na contagem da Wikipédia em espanhol (campeão do Descentralizado 2011 x "
     "campeão do Torneo del Inca 2011). No pacote per-supercopa, já é a edição de 2012.", True),
    ("", "División Intermedia (1984-1985)", "Liga 2",
     "2º nível entre a Primera e a Segunda División em 1984 e 1985. No pacote per-2, já são as edições 1984 "
     "Intermedia e 1985 Intermedia; 1986-1987 ficam na linha División Intermedia (ajuste do per-2).", True),
    ("", "Copa Perú (2006-2024)", "Liga 3",
     "Etapa Nacional da Copa Perú de 2006 a 2024, o 3º nível da época. No pacote per-3 (3º nível de cada época), "
     "já são as edições (o mata-mata da Etapa Nacional, sem as etapas de baixo).", True),
    ("", "Torneo Apertura", "Liga 1",
     "Turno ou título interno (Liga 1); não é campeonato à parte. No pacote per-1, já está como edição ou como "
     "fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Torneo Clausura", "Liga 1",
     "Turno ou título interno (Liga 1); não é campeonato à parte. No pacote per-1, já está como edição ou como "
     "fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Torneo de Verano", "Liga 1",
     "Turno ou título interno (Liga 1); não é campeonato à parte. No pacote per-1, já está como edição ou como "
     "fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Fase 1 (Liga 1)", "Liga 1",
     "Turno ou título interno (Liga 1); não é campeonato à parte. No pacote per-1, já está como edição ou como "
     "fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Fase 2 (Liga 1)", "Liga 1",
     "Turno ou título interno (Liga 1); não é campeonato à parte. No pacote per-1, já está como edição ou como "
     "fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Torneo Regional", "Liga 1",
     "Turno ou título interno (Liga 1); não é campeonato à parte. No pacote per-1, já está como edição ou como "
     "fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Torneo Plácido Galindo", "Liga 1",
     "Turno ou título interno (Liga 1); não é campeonato à parte. No pacote per-1, já está como edição ou como "
     "fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ],
    "ARG": [
    ("", "Trofeo de Campeones de la Superliga", "Trofeo de Campeones de la Liga Profesional",
     "Edição de 2019 (Racing x Tigre) da mesma decisão entre os campeões da temporada, antes da troca da Superliga"
     " pela LPF; decisão do Guilherme de 30/12/2026 (D-284). No pacote arg-trofeo-campeones, já é a edição de "
     "2019.", True),
    ("", "División Intermedia", "Primera Nacional",
     "2º nível da AAF de 1911 a 1926 (Intermedia, com as edições das ligas rivais FAF e AAm). No pacote arg-2 (2º "
     "nível de cada época), já são edições.", True),
    ("", "División Intermedia (1927-1932)", "Primera B Metropolitana",
     "3º nível da AFA de 1927 a 1932, abaixo da Primera División B. No pacote arg-3 (3º nível de cada época), já "
     "são edições.", True),
    ("", "Primera C Metropolitana (1900-1910 e 1933-1985)", "Primera B Metropolitana",
     "Os anos de 3º nível da linhagem da Primera C (Tercera División, Primera Amateur, Segunda e Primera C). No "
     "pacote arg-3 (3º nível de cada época), já são edições; a Primera C Metropolitana fica com os anos de 4º "
     "nível.", True),
    ("", "Copa de Honor (1936)", "Primera División",
     "Turno ou título interno (Primera División); não é campeonato à parte. No pacote arg-1, já está como edição "
     "ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Copa Campeonato (1936)", "Primera División",
     "Turno ou título interno (Primera División); não é campeonato à parte. No pacote arg-1, já está como edição "
     "ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Torneo Apertura", "Primera División",
     "Turno ou título interno (Primera División); não é campeonato à parte. No pacote arg-1, já está como edição "
     "ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Torneo Clausura", "Primera División",
     "Turno ou título interno (Primera División); não é campeonato à parte. No pacote arg-1, já está como edição "
     "ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Torneo Inicial", "Primera División",
     "Turno ou título interno (Primera División); não é campeonato à parte. No pacote arg-1, já está como edição "
     "ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Torneo Final", "Primera División",
     "Turno ou título interno (Primera División); não é campeonato à parte. No pacote arg-1, já está como edição "
     "ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ],
    "PAR": [
    ("", "Primera División C (Paraguay) (1939-1996)", "Primera División B (Paraguay)",
     "Os anos de 3º nível da linhagem da Primera C (Tercera División 1939-1951 e Segunda de Ascenso 1952-1996). No"
     " pacote par-3 (3º nível de cada época), já são edições; a Primera División C (Paraguay) fica com os anos de "
     "4º nível, desde 1997.", True),
    ("", "Torneo Apertura (Paraguay)", "Primera División de Paraguay",
     "Turno ou título interno (Primera División de Paraguay); não é campeonato à parte. No pacote par-1, já está "
     "como edição ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Torneo Clausura (Paraguay)", "Primera División de Paraguay",
     "Turno ou título interno (Primera División de Paraguay); não é campeonato à parte. No pacote par-1, já está "
     "como edição ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ],
    "CHI": [
    ("", "Tercera División A de Chile (1981-2011)", "Segunda División Profesional de Chile",
     "Os anos de 3º nível da Tercera División (Tercera A desde 2009), a mesma competição de hoje no 4º nível. No "
     "pacote chi-3 (3º nível de cada época), já são edições.", True),
    ("", "Serie B Profesional", "Primera B de Chile",
     "2º nível profissional de 1935 a 1941 (Sección Profesional). No pacote chi-2, já são as 6 edições.", True),
    ("", "División de Honor Amateur (DIVHA)", "Primera B de Chile",
     "2º nível de 1943 a 1951 (División de Ascenso 1943-1948 e DIVHA 1949-1951, da Asociación de Fútbol de "
     "Santiago, pela RSSSF). No pacote chi-2, já são edições.", True),
    ("", "Torneo de Apertura de la Primera División de Chile", "Primera División de Chile",
     "Turno ou título interno (Primera División de Chile); não é campeonato à parte. No pacote chi-1, já está como"
     " edição ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Torneo de Clausura de la Primera División de Chile", "Primera División de Chile",
     "Turno ou título interno (Primera División de Chile); não é campeonato à parte. No pacote chi-1, já está como"
     " edição ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Torneo de Transición de la Primera División de Chile", "Primera División de Chile",
     "Turno ou título interno (Primera División de Chile); não é campeonato à parte. No pacote chi-1, já está como"
     " edição ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ],
    "VEN": [
    ("", "Segunda División B de Venezuela", "Tercera División de Venezuela",
     "3º nível de 2006/07 a 2011/12. No pacote ven-3 (3º nível de cada época), já são as 6 edições.", True),
    ("", "Torneo Aspirantes de Venezuela (1999-2005)", "Tercera División de Venezuela",
     "Torneio amador de acesso, 3º nível de 1999/00 a 2005/06. No pacote ven-3, já são as 7 edições; 1990-1995 "
     "ficam na linha Torneo Aspirantes de Venezuela (ajuste do ven-3).", True),
    ("", "Segunda División amateur de Venezuela (1944)", "Segunda División de Venezuela",
     "2º nível da era amadora em 1944 (clubes de Caracas). No pacote ven-2, já é a edição de 1944; 1939 fica na "
     "linha Segunda División amateur de Venezuela (ajuste do ven-2).", True),
    ("", "Torneo Apertura (Primera División de Venezuela)", "Primera División de Venezuela",
     "Turno ou título interno (Primera División de Venezuela); não é campeonato à parte. No pacote ven-1, já está "
     "como edição ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Torneo Clausura (Primera División de Venezuela)", "Primera División de Venezuela",
     "Turno ou título interno (Primera División de Venezuela); não é campeonato à parte. No pacote ven-1, já está "
     "como edição ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ],
    "ECU": [
    ("", "Copa Ecuador (1970)", "Copa Ecuador",
     "Edição única de 1970 (torneio de 3 clubes); a FEF diz que não tem vínculo com a Copa Ecuador atual, mas o "
     "pacote ecu-copa a conta como edição. No pacote ecu-copa, já é a edição de 1970.", True),
    ("", "Torneo Apertura", "Serie A",
     "Turno ou título interno (Serie A); não é campeonato à parte. No pacote ecu-1, já está como edição ou como "
     "fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Torneo Clausura", "Serie A",
     "Turno ou título interno (Serie A); não é campeonato à parte. No pacote ecu-1, já está como edição ou como "
     "fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ],
    "BOL": [
    ("", "Torneo Apertura (Bolivia)", "División Profesional del Fútbol Boliviano",
     "Turno ou título interno (División Profesional del Fútbol Boliviano); não é campeonato à parte. No pacote "
     "bol-1, já está como edição ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Torneo Clausura (Bolivia)", "División Profesional del Fútbol Boliviano",
     "Turno ou título interno (División Profesional del Fútbol Boliviano); não é campeonato à parte. No pacote "
     "bol-1, já está como edição ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Torneo de Adecuación (Bolivia)", "División Profesional del Fútbol Boliviano",
     "Turno ou título interno (División Profesional del Fútbol Boliviano); não é campeonato à parte. No pacote "
     "bol-1, já está como edição ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ],
    "COL": [
    ("", "Torneo Apertura (Categoría Primera A)", "Categoría Primera A",
     "Turno ou título interno (Categoría Primera A); não é campeonato à parte. No pacote col-1, já está como "
     "edição ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Torneo Finalización (Categoría Primera A)", "Categoría Primera A",
     "Turno ou título interno (Categoría Primera A); não é campeonato à parte. No pacote col-1, já está como "
     "edição ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Torneo I (Categoría Primera B)", "Categoría Primera B",
     "Turno ou título interno (Categoría Primera B); não é campeonato à parte. No pacote col-2, já está como "
     "edição ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Torneo II (Categoría Primera B)", "Categoría Primera B",
     "Turno ou título interno (Categoría Primera B); não é campeonato à parte. No pacote col-2, já está como "
     "edição ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ],
    "URU": [
    ("", "Torneo Apertura (Uruguay)", "Primera División de Uruguay",
     "Turno ou título interno (Primera División de Uruguay); não é campeonato à parte. No pacote uru-1, já está "
     "como edição ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Torneo Clausura (Uruguay)", "Primera División de Uruguay",
     "Turno ou título interno (Primera División de Uruguay); não é campeonato à parte. No pacote uru-1, já está "
     "como edição ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ("", "Torneo Intermedio (Uruguay)", "Primera División de Uruguay",
     "Turno ou título interno (Primera División de Uruguay); não é campeonato à parte. No pacote uru-1, já está "
     "como edição ou como fase (edicoes.csv ou a coluna fase do partidas.csv).", True),
    ],
    "COD": [
    ("", "Coupe du Congo (1964-1997)", "Linafoot Ligue 1",
     "É a Coupe du Congo/Zaïre de 1964 a 1989 e de 1992 a 1997, quando ela foi o campeonato nacional entre os "
     "campeões regionais: o pacote cod-1 e a RSSSF contam essas edições como títulos de campeonato, e a RSSSF "
     "também na lista da copa (títulos de campeonato e de copa ao mesmo tempo).", True),
    ],
    "ERI": [
    ("MA", "Maekel League (1994-2023)", "Eritrean Premier League",
     "São as edições da liga da Zona Central (Zoba Maekel, Asmara) de 1994/95 a 2023 que valeram como o campeonato"
     " da Eritreia: o pacote eri-1 e a RSSSF as contam como títulos nacionais. Fica de fora a de 2006, quando o "
     "título saiu do National Championship entre as regiões.", True, ""),
    ],
    "CTA": [
    ("BGF", "Ligue de Football de Bangui (1968-2024)", "Super Ligue",
     "São os anos em que a liga da cidade de Bangui foi o campeonato da República Centro-Africana: o Championnat "
     "National de 1968 a 2006, só com clubes de Bangui, e a 1ª divisão da Ligue de Bangui de 2008 a 2024/25. O "
     "pacote cta-1 conta esses anos como títulos nacionais, como a lista da RSSSF.", True, ""),
    ],
    "MLI": [
    ("BKO", "Championnat du District de Bamako (1966-1979)", "Ligue 1",
     "São os anos de 1966 a 1979, quando o título do Mali era disputado só entre os clubes de Bamako "
     "('apparently', RSSSF): o pacote mli-1 conta essas 12 edições como Championnat de Bamako, títulos da Ligue 1.", True, ""),
    ],
    "BDI": [
    ("BM", "Championnat de la Fédération de Football de Bujumbura (2001-2004)", "Burundi Ligue A",
     "São as edições de 2001, 2003 e 2004, quando a liga de Bujumbura foi o 1º nível do Burundi: o pacote bdi-1 as"
     " conta como campeonato nacional (a de 2003 foi interrompida, sem campeão).", True, ""),
    ],
    "LES": [
    ("", "Lesotho Independence Cup (1999)", "Lesotho Premier League",
     "É a edição de outubro de 1999 da Independence Cup (grupo dos 4 primeiros), que foi o 'Championship Playoff' "
     "da liga de 1999 (RSSSF): o pacote les-1 a conta como a fase final dessa edição (decisão do Guilherme de "
     "23/12/2026).", True),
    ],
    "HKG": [
    ("", "Hong Kong First Division League (1908-2013)", "Hong Kong Premier League",
     "Era de topo da Hong Kong First Division League (1908-09 a 2013-14), o campeonato de Hong Kong antes da "
     "Premier League; o pacote hkg-1 conta essas 103 temporadas no Campeonato Honconguês (a liga segue no 2º nível"
     " desde 2014-15, em linha própria).", True),
    ],
    "IND": [
    ("", "Indian Football League (2007-2021)", "Indian Super League",
     "A I-League no 1º nível, de 2007/08 a 2021/22 (dividido com a ISL desde 2017/18); o pacote ind-1 conta essas "
     "15 temporadas no Campeonato Indiano. Desde 2022/23 a liga segue no 2º nível, em linha própria.", True),
    ],
    "SRI": [
    ("", "Sri Lanka Champions League (1985-2018)", "Sri Lanka Super League",
     "A liga da FFSL no 1º nível, de 1985 a 2018/19 (Colombo Football League, Bristol League, Premier League e "
     "Champions League); o pacote sri-1 conta essas 34 temporadas no Campeonato Cingalês. Desde 2022 a liga segue "
     "no 2º nível, em linha própria.", True),
    ],
    "SGP": [
    ("", "Singapore Football League Division One (1975-1987)", "Singapore Premier League",
     "A NFL Division One no 1º nível, de 1975 a 1987, antes da FAS Premier League; o pacote sgp-1 conta essas 13 "
     "temporadas no Campeonato Singapuriano. Desde 1988 a liga segue no 2º nível, em linha própria.", True),
    ],
    "IRN": [
    ("", "Azadegan League (1991-2000)", "Persian Gulf Pro League",
     "A Azadegan League no 1º nível, de 1991/92 a 2000/01, antes da Iran Pro League; o pacote irn-1 conta essas 10"
     " temporadas no campeonato iraniano. Desde 2001/02 a liga segue no 2º nível, em linha própria.", True),
    ],
    "AFG": [
    ("KAB", "Kabul A Division Football League (1946-2006)", "Afghanistan Champions League",
     "A liga da cidade de Cabul (Kabul City League na RSSSF) como 1º nível de fato do país, de 1946 a 2006; o "
     "pacote afg-1 conta as 18 temporadas com campeão conhecido no Campeonato Afegão. Desde 2007 a liga segue num "
     "nível de baixo, em linha própria.", True, ""),
    ("KAB", "Kabul Premier League (2007-2011)", "Afghanistan Champions League",
     "A liga de Cabul como 1º nível de fato do país, de 2007 a 2011, antes da Afghan Premier League; o pacote "
     "afg-1 conta as 4 temporadas com campeão (2007 e 2009 a 2011) no Campeonato Afegão. Desde 2012 a liga segue "
     "no 3º nível, em linha própria.", True, ""),
    ],
    "BAN": [
    ("DHA", "Dhaka First Division League (1948-1991)", "Bangladesh Football League",
     "A liga de Dhaka como 1º nível de fato do Paquistão Oriental e de Bangladesh, de 1948 a 1991/92; o pacote "
     "ban-1 conta essas 42 temporadas no Campeonato Bangladês. A liga seguiu no 2º nível de 1993 a 2006, em linha "
     "própria.", True, ""),
    ],
    "BHU": [
    ("15", "Thimphu League (1986-2011)", "Bhutan Premier League",
     "A liga de Thimphu (A-Division) como 1º nível de fato do Butão, em 1986 e de 1996 a 2011; o pacote bhu-1 "
     "conta essas 17 temporadas no Campeonato Butanês. Desde 2012 a liga segue num nível de baixo, em linha "
     "própria.", True, ""),
    ],
    "PHI": [
    ("", "Philippines Football League Finals Series (2017)", "Philippines Football League",
     "Mata-mata dos 4 primeiros que decidiu o campeão da PFL de 2017; o pacote phi-1 conta esses jogos dentro da "
     "edição de 2017. A edição de 2025, à parte e sem dar o título, fica em linha própria.", True),
    ],
    "LAO": [
    ("", "National Games Football Tournament (2000)", "Lao League 1",
     "O torneio de futebol dos 6º Jogos Nacionais (Vientiane, novembro de 2000), que a RSSSF e o pacote lao-1 "
     "contam como o campeonato do país de 2000. As outras edições ficam em linha própria.", True),
    ],
    "KSA": [
    ("WES", "Western Region League (1957-1960)", "His Majesty's League",
     "A liga da Região Ocidental que, de 1957/58 a 1960/61, foi a própria fase nacional, por pontos: as 4 "
     "primeiras edições do His Majesty's League (comissão de documentação da SAFF, Al-Jazirah de 09/08/2026), que "
     "o pacote ksa-1 conta no campeonato saudita. De 1961/62 a 1973/74 a liga foi a fase regional, em linha "
     "própria.", True, ""),
    ],
    "BAH": [
    ("NP", "New Providence Football League", "BFA Senior League",
     "Liga da ilha de New Providence: de 1990-91 a 2007, a fase classificatória da final nacional da BFA, e em "
     "2008-09 renomeada BFA Senior League (RSSSF); os anos em que foi o topo do país (1954 a 1989-90) são linha "
     "própria, a New Providence Football League (1954-1990), D-281.", False, ""),
    ],
    "VIR": [
    ("STX", "St. Croix Soccer League", "U.S. Virgin Islands Premier League",
     "Liga da ilha de Saint Croix que, desde 1997-98, manda os 2 primeiros ao quadrangular final da USVISA, que dá"
     " o título nacional; é fase classificatória do título (o pacote vir-1 conta só a fase final); os anos antes "
     "de 1997-98 são linha própria, a St. Croix Soccer League (1968-1997), D-281.", False, ""),
    ("STT", "St. Thomas and St. John Soccer League", "U.S. Virgin Islands Premier League",
     "Liga das ilhas de Saint Thomas e Saint John que, desde 1997-98, manda os 2 primeiros ao quadrangular final "
     "da USVISA, que dá o título nacional; é fase classificatória do título (o pacote vir-1 conta só a fase "
     "final); os anos antes de 1997-98 são linha própria, a St. Thomas and St. John Soccer League (1971-1997), "
     "D-281.", False, ""),
    ],
    "NZL": [
    ("", "Central League (1970-2020)", "Northern League",
     "Grupo Central League do pacote nzl-2 (ligas regionais da Nova Zelândia, 2º nível, cujo slug está na linha "
     "Northern League): 1970-1999 e 2005-2020 (1978-1979 só a tabela). O título é da Central League, não da "
     "Northern; os anos que faltam (1968-1969) ficam na linha Central League.", True),
    ("", "Central League (desde 2021)", "New Zealand National League",
     "Fase regional da National League desde 2021 (2021 só a fase regional, sem campeão, D-304): grupo Central League da fase regional do pacote nzl-1 (3 vagas "
     "na fase de campeonato). O título é regional, mas os jogos já estão no nzl-1.", True),
    ("", "Southern League (1970-2019)", "Northern League",
     "Grupos Southern League, Southern League Norte e Sul e a decisão no pacote nzl-2 (2º nível, slug na linha "
     "Northern League) de 1970 a 1999 (jogos desde 1980), e a 2ª fase Southern League de 2018-2019. O título é da "
     "Southern League; 1968-1969 ficam na linha Southern League.", True),
    ("", "Southern League (desde 2021)", "New Zealand National League",
     "Fase regional da National League desde 2021 (2021 só a fase regional, sem campeão, D-304): grupo Southern League da fase regional do pacote nzl-1 (2 vagas"
     " na fase de campeonato). O título é regional, mas os jogos já estão no nzl-1.", True),
    ("", "NRFL Championship (desde 2021)", "Northern League",
     "Grupo NRFL Championship do pacote nzl-2 (2º nível, slug na linha Northern League) de 2021 a 2026. 1965-2020 "
     "ficam na linha NRFL Championship.", True),
    ("", "Central League 2", "Northern League",
     "Grupo Central League 2 do pacote nzl-2 (2º nível, slug na linha Northern League) desde a criação, em 2025.", True),
    ("CAN", "Canterbury Premiership League", "Northern League",
     "Grupo Mainland Premier League (1998-2021, com jogos) e Canterbury Premier League (2023-2025, só a tabela) do"
     " pacote nzl-2 (2º nível, slug na linha Northern League). 2022, 2026 e os jogos de 2023-2025 são ajuste do "
     "nzl-2.", True, ""),
    ("NSN", "Nelson Bays Premiership League (desde 2023)", "Northern League",
     "Grupo Nelson Premiership do pacote nzl-2 (2º nível, slug na linha Northern League): tabela final e campeão "
     "de 2023 a 2025, sem jogos. Os jogos e 2026 em diante são ajuste do nzl-2; os anos até 2022 ficam na linha "
     "Nelson Bays Premiership League.", True, ""),
    ("SOU", "FootballSouth Premier League", "Northern League",
     "Grupo Football South Premier League do pacote nzl-2 (2º nível, slug na linha Northern League) em todas as "
     "temporadas de 2000 a 2026, com a 2ª fase Football South Championship de 2018, 2019 e 2021.", True, ""),
    ("CAP", "Capital Premier (2000-2004)", "Northern League",
     "Grupo Capital Premier League do pacote nzl-2 (slug na linha Northern League) de 2000 a 2004, anos de 2º "
     "nível sem a Central League. Os anos de 3º nível ficam na linha Capital Premier.", True, ""),
    ("CAP", "Capital Premier (2021-2024)", "Northern League",
     "Grupo Capital Premier League do pacote nzl-2 (slug na linha Northern League) de 2021 a 2024, anos de 2º "
     "nível abaixo da Central League (1ª fase da National League).", True, ""),
    ("CEN", "Central Federation League (2000-2004)", "Northern League",
     "Grupo Central Federation League do pacote nzl-2 (slug na linha Northern League) de 2000 a 2004, anos de 2º "
     "nível sem a Central League. Os anos de 3º nível ficam na linha Central Federation League.", True, ""),
    ("CEN", "Central Federation League (2021-2024)", "Northern League",
     "Grupo Central Federation League do pacote nzl-2 (slug na linha Northern League) de 2021 a 2024, anos de 2º "
     "nível abaixo da Central League.", True, ""),
    ],
    "NCL": [
    ("ILE", "Championnat des Îles", "Super Ligue",
     "Fase classificatória das ilhas para o título de 2001 a 2011 (fase nacional até 2001, playoff com o campeão "
     "da Grande Terre de 2002 a 2011), como a Division d'Honneur de Grande Terre. O pacote ncl-1 não tem esses "
     "jogos: ajuste do ncl-1, ou fora, a revisão decide. SUBSTITUI a entrada atual de PARTES (que liga esta linha "
     "à Promotion d'Honneur).", False, ""),
    ("ILE", "Championnat des Îles (desde 2012)", "Promotion d'Honneur",
     "Grupo das ilhas (Lifou, Maré, Ouvéa) no 2º nível desde 2012; o vencedor vai ao acesso à Super Ligue. O "
     "pacote ncl-2 o tem como grupo: jogos em 2014, 2016-2018, 2020, 2022 e 2026, e só o promovido ou o campeão em"
     " 2013, 2015, 2019 e 2023. 2012 e os anos sem jogos são ajuste do ncl-2.", True, ""),
    ("LIF", "Championnat de Lifou (desde 2022)", "Promotion d'Honneur",
     "Grupo PH Lifou da Promotion d'Honneur no pacote ncl-2 desde 2022 (jogos em 2022 e 2026). 2023-2025 são "
     "ajuste do ncl-2; os anos até 2021 ficam na linha Championnat de Lifou.", True, ""),
    ("MAR", "Championnat de Maré (desde 2022)", "Promotion d'Honneur",
     "Grupo PH Maré da Promotion d'Honneur no pacote ncl-2 desde 2022 (jogos em 2026; em 2022 só os nomes dos "
     "clubes). 2023-2025 são ajuste do ncl-2; os anos até 2021 ficam na linha Championnat de Maré.", True, ""),
    ("OUV", "Championnat d'Ouvéa (desde 2022)", "Promotion d'Honneur",
     "Grupo PH Ouvéa da Promotion d'Honneur no pacote ncl-2 desde 2022 (jogos em 2026 e a tabela de 2022). "
     "2023-2025 são ajuste do ncl-2; os anos até 2021 ficam na linha Championnat d'Ouvéa.", True, ""),
    ],
    "VAN": [
    ("", "Vanuatu Club Championship", "VFF Champions League",
     "Decisão do título geral entre o campeão nacional e o de Port Vila nos anos sem os clubes de Port Vila no "
     "nacional (2016, 2018, 2019). O pacote van-1 a conta como fase 'Desempate do título' dessas edições.", True),
    ],
}
for _pais, _novas in REVISAO_PARTES.items():
    _atuais = PARTES.setdefault(_pais, [])
    for _nova in _novas:
        _atuais[:] = [_p for _p in _atuais if (_p[0], _p[1]) != (_nova[0], _nova[1])] + [_nova]

# turnos que viraram parte (INVU2-005) e o pai novo do Grand Final de Hong Kong (INVA-001)
PAI_DO_TURNO["RUS"].pop(("", "Pervenstvo RSFSR po futbolu sredi klubnykh komand"), None)
PAI_DO_TURNO["HKG"][("", "Hong Kong First Division Grand Final")] = "Hong Kong First Division League (1908-2013)"

# pacotes que existiam sem linha ligada (INVS)
SLUGS.setdefault("VEN", {})[("", "Supercopa de Venezuela")] = "ven-supercopa"
SLUGS.setdefault("CHI", {})[("", "Supercopa de Chile")] = "chi-supercopa"
SLUGS.setdefault("CHI", {})[("", "Copa de la Liga de Chile")] = "chi-copa-liga"
SLUGS.setdefault("COL", {})[("", "Superliga de Colombia")] = "col-supercopa"
SLUGS.setdefault("ECU", {})[("", "Supercopa Ecuador")] = "ecu-supercopa"
SLUGS.setdefault("URU", {})[("", "Supercopa Uruguaya")] = "uru-supercopa"
SLUGS.setdefault("PER", {})[("", "Copa Bicentenario")] = "per-copa-bicentenario"
SLUGS.setdefault("PER", {})[("", "Copa de la Liga")] = "per-copa-liga"
SLUGS.setdefault("PER", {})[("", "Torneo del Inca")] = "per-torneo-inca"
SLUGS.setdefault("PER", {})[("", "Supercopa Peruana")] = "per-supercopa"
SLUGS.setdefault("PAR", {})[("", "Supercopa Paraguay")] = "par-supercopa"
SLUGS.setdefault("ARG", {})[("", "Copa de la Superliga")] = "arg-copa-superliga"
SLUGS.setdefault("BOL", {})[("", "Copa Bolivia")] = "bol-copa-liga"
SLUGS.setdefault("BOL", {})[("", "Torneo Play Off de la Liga")] = "bol-torneo-play-off"

# D-274: a copa nacional da camada 4, por país: (uf, nome) da linha; sem entrada, o país fica sem copa na camada 4
COPA_PRINCIPAL = {
    "ENG": ("", "FA Cup"),
    "ITA": ("", "Coppa Italia"),
    "ESP": ("", "Copa del Rey"),
    "GER": ("", "DFB-Pokal"),
    "GDR": ("", "FDGB-Pokal"),
    "FRA": ("", "Coupe de France"),
    "POR": ("", "Taça de Portugal"),
    "BEL": ("", "Beker van België"),
    "NED": ("", "KNVB Beker"),
    "TUR": ("", "Türkiye Kupası"),
    "GRE": ("", "Kypello Elladas"),
    "CZE": ("", "Pohár FAČR"),
    "TCH": ("", "Československý pohár"),
    "POL": ("", "Puchar Polski"),
    "NOR": ("", "Norgesmesterskapet i fotball"),
    "DEN": ("", "Landspokalturneringen"),
    "CYP": ("", "Kypello Kyprou"),
    "SUI": ("", "Schweizer Cup"),
    "AUT": ("", "ÖFB-Cup"),
    "HUN": ("", "Magyar Kupa"),
    "CRO": ("", "Hrvatski nogometni kup"),
    "SWE": ("", "Svenska Cupen"),
    "SCO": ("", "Scottish Cup"),
    "ROU": ("", "Cupa României"),
    "UKR": ("", "Kubok Ukrainy"),
    "AZE": ("", "Azərbaycan Kuboku"),
    "ISR": ("", "Gvia HaMedina"),
    "SVN": ("", "Pokal Nogometne zveze Slovenije"),
    "SVK": ("", "Slovenský pohár"),
    "BUL": ("", "Kupa na Bulgaria"),
    "SRB": ("", "Kup Srbije"),
    "YUG": ("", "Kup maršala Tita"),
    "RUS": ("", "Kubok Rossii po futbolu"),
    "URS": ("", "Kubok SSSR po futbolu"),
    "ISL": ("", "Mjólkurbikarinn"),
    "IRL": ("", "FAI Cup"),
    "ARM": ("", "Hayastani Gavat"),
    "LVA": ("", "Latvijas kauss"),
    "BIH": ("", "Kup Bosne i Hercegovine"),
    "KVX": ("", "Kupa e Kosovës"),
    "FIN": ("", "Suomen Cup"),
    "KAZ": ("", "Qazaqstan Kubogy"),
    "MDA": ("", "Cupa Moldovei"),
    "FRO": ("", "Løgmanssteypið"),
    "ALB": ("", "Kupa e Shqipërisë"),
    "MKD": ("", "Kup na Makedonija"),
    "BLR": ("", "Kubak Belarusi"),
    "LTU": ("", "LFF taurė"),
    "GIB": ("", "Rock Cup"),
    "AND": ("", "Copa Constitució"),
    "MLT": ("", "Maltese FA Trophy"),
    "EST": ("", "Eesti karikas"),
    "GEO": ("", "Sakartvelos Tasi"),
    "NIR": ("", "Irish Cup"),
    "LUX": ("", "Coupe de Luxembourg"),
    "MNE": ("", "Kup Crne Gore"),
    "WAL": ("", "Welsh Cup"),
    "SMR": ("", "Coppa Titano"),
    "LIE": ("", "Liechtensteiner Cup"),
    "ARG": ("", "Copa Argentina"),
    "BRA": ("", "Copa do Brasil"),
    "CHI": ("", "Copa Chile"),
    "COL": ("", "Copa Colombia"),
    "ECU": ("", "Copa Ecuador"),
    "PAR": ("", "Copa Paraguay"),
    "URU": ("", "Copa AUF Uruguay"),
    "VEN": ("", "Copa Venezuela"),
    "ALG": ("", "Coupe d'Algérie"),
    "ANG": ("", "Taça de Angola"),
    "BDI": ("", "Coupe du Président de la République"),
    "BEN": ("", "Coupe du Bénin"),
    "BFA": ("", "Coupe du Faso"),
    "BOT": ("", "Botswana FA Challenge Cup"),
    "CGO": ("", "Coupe du Congo"),
    "CHA": ("", "Coupe du Tchad"),
    "CIV": ("", "Coupe de Côte d'Ivoire"),
    "CMR": ("", "Coupe du Cameroun"),
    "COD": ("", "Coupe du Congo"),
    "COM": ("", "Coupe des Comores"),
    "CPV": ("", "Taça Nacional de Cabo Verde"),
    "CTA": ("", "Coupe de Centrafrique"),
    "DJI": ("", "Coupe de Djibouti"),
    "EGY": ("", "Egypt Cup"),
    "EQG": ("", "Copa de S.E. el Presidente de la República"),
    "ERI": ("", "Eritrean Cup"),
    "ETH": ("", "Ethiopian Cup"),
    "GAB": ("", "Coupe du Gabon Interclubs"),
    "GAM": ("", "GFF Cup"),
    "GHA": ("", "Ghana FA Cup"),
    "GNB": ("", "Taça Nacional da Guiné-Bissau"),
    "GUI": ("", "Coupe de Guinée"),
    "KEN": ("", "FKF Cup"),
    "LBR": ("", "Liberian FA Cup"),
    "LBY": ("", "Libyan Cup"),
    "LES": ("", "Lesotho Independence Cup"),
    "MAD": ("", "Coupe de Madagascar"),
    "MAR": ("", "Coupe du Trône"),
    "MLI": ("", "Coupe du Mali"),
    "MOZ": ("", "Taça de Moçambique"),
    "MRI": ("", "MFA Cup"),
    "MTN": ("", "Coupe du Président de la République"),
    "MWI": ("", "FAM Cup"),
    "NAM": ("", "NFA Cup"),
    "NGA": ("", "Federation Cup"),
    "NIG": ("", "Coupe du Niger"),
    "RSA": ("", "Nedbank Cup"),
    "RWA": ("", "Rwanda Peace Cup"),
    "SDN": ("", "Sudan Cup"),
    "SEN": ("", "Coupe du Sénégal"),
    "SEY": ("", "Seychelles FA Cup"),
    "SLE": ("", "Sierra Leonean FA Cup"),
    "SOM": ("", "Somalia Cup"),
    "SSD": ("", "South Sudan National Cup"),
    "STP": ("", "Taça Nacional de São Tomé e Príncipe"),
    "SWZ": ("", "Ingwenyama Cup"),
    "TAN": ("", "Federation Cup"),
    "TOG": ("", "Coupe du Togo"),
    "TUN": ("", "Coupe de Tunisie"),
    "UGA": ("", "Uganda Cup"),
    "ZAM": ("", "ABSA Cup"),
    "ZAN": ("", "Zanzibar FA Cup"),
    "ZIM": ("", "Cup of Zimbabwe"),
    "AUS": ("", "Australia Cup"),
    "BAN": ("", "Federation Cup"),
    "BHR": ("", "Bahraini King's Cup"),
    "BRU": ("", "Brunei FA Cup"),
    "CAM": ("", "Hun Sen Cup"),
    "CHN": ("", "Chinese FA Cup"),
    "GUM": ("", "Guam FA Cup"),
    "HKG": ("", "Hong Kong FA Cup"),
    "IDN": ("", "Piala Indonesia"),
    "IND": ("", "AIFF Super Cup"),
    "IRN": ("", "Hazfi Cup"),
    "IRQ": ("", "Iraq FA Cup"),
    "JOR": ("", "Jordan FA Cup"),
    "JPN": ("", "Emperor's Cup"),
    "KGZ": ("", "Kyrgyzstan Cup"),
    "KOR": ("", "Korea Cup"),
    "KSA": ("", "King's Cup"),
    "KUW": ("", "Kuwait Emir Cup"),
    "LAO": ("", "Prime Minister's Cup"),
    "LIB": ("", "Lebanese FA Cup"),
    "MAC": ("", "Taça de Macau"),
    "MAS": ("", "Malaysia FA Cup"),
    "MDV": ("", "Maldives FA Cup"),
    "MNG": ("", "MFF Cup"),
    "MYA": ("", "M League Cup"),
    "NEP": ("", "National League Cup"),
    "OMA": ("", "Sultan Qaboos Cup"),
    "PAK": ("", "PFF National Challenge Cup"),
    "PHI": ("", "Copa Paulino Alcantara"),
    "PLE": ("", "Palestine Cup"),
    "PRK": ("", "Hwaebul Cup"),
    "QAT": ("", "Amir of Qatar Cup"),
    "SGP": ("", "Singapore Cup"),
    "SRI": ("", "Sri Lanka FA Cup"),
    "SYR": ("", "Syrian Cup"),
    "THA": ("", "Thai FA Cup"),
    "TJK": ("", "Tajikistan Cup"),
    "TKM": ("", "Turkmenistan Cup"),
    "TLS": ("", "Taça 12 de Novembro"),
    "TPE": ("", "Taiwan President FA Cup"),
    "UAE": ("", "UAE President's Cup"),
    "UZB": ("", "Uzbekistan Cup"),
    "VIE": ("", "Vietnamese National Cup"),
    "YEM": ("", "Yemeni President Cup"),
    "MEX": ("", "Copa México"),
    "USA": ("", "U.S. Open Cup"),
    "CAN": ("", "Canadian Championship"),
    "CRC": ("", "Torneo de Copa de Costa Rica"),
    "PAN": ("", "Torneo de Copa de Panamá"),
    "JAM": ("", "JFF Champions Cup"),
    "HON": ("", "Copa de Honduras"),
    "GUA": ("", "Copa de Guatemala"),
    "SLV": ("", "Copa Presidente"),
    "NCA": ("", "Copa Primera"),
    "BLZ": ("", "FFB Cup"),
    "CUW": ("", "Kopa Kòrsou"),
    "HAI": ("", "Coupe d'Haïti"),
    "DOM": ("", "Copa Dominicana de Fútbol"),
    "PUR": ("", "Copa Luis Villarejo"),
    "TRI": ("", "FA Trophy"),
    "GUY": ("", "GFF Super 16 Cup"),
    "SUR": ("", "Beker van Suriname"),
    "AIA": ("", "AFA President's Cup"),
    "BAH": ("", "BFA FA Cup"),
    "BER": ("", "Bermuda FA Cup"),
    "CAY": ("", "CIFA FA Cup"),
    "TCA": ("", "PPL Cup"),
    "VGB": ("", "BVIFA FA Cup"),
    "VIR": ("", "USVI President's Cup"),
    "ATG": ("", "Antigua and Barbuda FA Cup"),
    "BRB": ("", "Barbados FA Cup"),
    "DMA": ("", "DFA Knock-Out Tournament"),
    "GRN": ("", "GFA Super Cup"),
    "LCA": ("", "Saint Lucia FA Cup"),
    "SKN": ("", "Saint Kitts and Nevis National Cup"),
    "VIN": ("", "SVGFF Knock-Out Cup"),
    "ARU": ("", "Copa Betico Croes"),
    "GLP": ("", "Coupe de Guadeloupe"),
    "GUF": ("", "Coupe de Guyane"),
    "MTQ": ("", "Coupe de la Martinique"),
    "SMN": ("", "Coupe de Saint-Martin"),
    "SXM": ("", "SXMFF League Cup"),
    "NZL": ("", "Chatham Cup"),
    "SOL": ("", "Knockout Championship"),
    "FIJ": ("", "Fiji FA Cup Tournament"),
    "NCL": ("", "Coupe de Calédonie"),
    "TAH": ("", "Coupe de Polynésie"),
    "COK": ("", "Cook Islands Cup"),
    "SAM": ("", "Samoa Cup"),
    "ASA": ("", "FFAS President's Cup"),
    "TGA": ("", "Tonga Cup"),
    "TUV": ("", "Independence Cup"),
}

# D-275: classe das linhas de escopo internacional: "zona" (logo depois da 2ª divisão) ou "menor" (com os torneios
# nacionais secundários); sem entrada, "menor"
INTERNACIONAL = {
    "UEFA": {
        "Inter-Cities Fairs Cup": "zona",
        "Mitropa Cup": "zona",
        "Mitropa Super Cup": "menor",
        "Copa Latina": "zona",
        "Balkans Cup": "zona",
        "Coppa delle Alpi": "menor",
        "International Football Cup": "zona",
        "Challenge-Cup": "zona",
        "Copa dels Pirineus": "zona",
        "Anglo-Italian Cup": "menor",
        "Anglo-Italian League Cup": "menor",
        "Texaco Cup": "menor",
        "Texaco (All-Ireland) Cup": "menor",
        "Anglo-Scottish Cup": "menor",
        "Dublin and Belfast Inter-City Cup": "menor",
        "North-South Cup": "menor",
        "Blaxnit Cup": "menor",
        "Tyler Cup": "menor",
        "Setanta Sports Cup": "menor",
        "Champions Cup": "menor",
        "Royal League": "zona",
        "Baltic League": "zona",
        "Commonwealth of Independent States Cup": "zona",
        "Copa Ibérica": "menor",
        "Atlantic Cup": "menor",
        "Česko-slovenský Superpohár": "menor",
        "Baltic League (1990)": "zona",
        "Challenge International du Nord": "zona",
        "Liivimaa karikas": "menor",
    },
    "CONMEBOL": {
        "Tie Cup": "zona",
        "Copa de Honor Cousenier": "zona",
        "Copa Aldao": "zona",
        "Copa Simón Bolívar": "zona",
        "Copa de Confraternidad Escobar-Gerona": "menor",
        "Copa del Atlántico de Clubes": "menor",
    },
    "CAF": {
        "CECAFA Club Championship": "zona",
        "CECAFA Nile Basin Cup": "zona",
        "Coupe nord-africaine des clubs champions": "zona",
        "Coupe nord-africaine des vainqueurs de coupe": "zona",
        "Supercoupe de l'UNAF": "zona",
        "Coupe de l'UNAF des clubs": "zona",
        "Coupe du Maghreb des clubs champions": "zona",
        "Coupe du Maghreb des vainqueurs de coupe": "zona",
        "Coupe UNIFFAC des clubs": "zona",
        "WAFU Club Championship": "zona",
        "Coupe des clubs champions de l'océan Indien": "zona",
        "Éliminatoires zone Océan Indien": "menor",
        "Championnat d'Afrique du Nord": "zona",
        "Coupe d'Afrique du Nord": "zona",
        "Coupe de l'A.O.F.": "zona",
        "Coupe de l'A.E.F.": "menor",
        "Professional Rhodesia and Nyasaland Football League": "menor",
        "Inter-Rhodesia Castle Cup": "menor",
        "Stanley Pool Championship": "menor",
        "Stanley Pool Cup": "menor",
        "Championnat de l'Est": "zona",
    },
    "AFC": {
        "Gulf Club Champions League": "zona",
        "ASEAN Club Championship": "zona",
        "Mekong Club Championship": "zona",
        "A3 Champions Cup": "zona",
        "Marianas Club Championship": "menor",
        "FAM-FAS League Champions Cup": "menor",
        "FAM-FAS Cup Champions Cup": "menor",
        "Qatar-UAE Super Shield": "menor",
        "Qatar-UAE Super Cup": "menor",
        "Qatar-UAE Challenge Shield": "menor",
        "Qatar-UAE Challenge Cup": "menor",
    },
    "CONCACAF": {
        "Campeonato Centroamericano de Clubes": "zona",
        "Copa Centroamericana de Concacaf": "zona",
        "Copa Interclubes UNCAF": "zona",
        "Copa Fraternidad": "zona",
        "CFU Club Championship": "zona",
        "CONCACAF Caribbean Cup": "zona",
        "Caribbean Club Shield": "zona",
        "Leagues Cup": "zona",
        "Campeones Cup": "menor",
        "North American SuperLiga": "menor",
        "North American Club Championship": "menor",
        "Coupe D.O.M.": "zona",
        "ABC Cup": "menor",
        "Kopa ABC": "menor",
        "Division Excellence": "menor",
        "SXM Elite Championship": "menor",
        "Ligue des Antilles": "zona",
        "Coupe La Protectrice": "menor",
        "Coupe des Coupes": "menor",
    },
    "MUNDO": {
        "Copa Gran Almirante Pedro Luis Brion": "menor",
        "Arab Club Champions Cup": "zona",
        "Arab Cup Winners' Cup": "zona",
        "Arab Super Cup": "zona",
        "Coupe des clubs champions de l'Outre-Mer": "menor",
    },
    "OFC": {
        "Coupe T.O.M.": "menor",
    },
}

# D-273: linhas que a coleta pula (conjunto, sem fonte, em andamento, aguarda decisão)
MARCAS = {
    "ITA": {
        ("", "Terza Divisione"): "conjunto",
        ("", "Quarta Divisione"): "conjunto",
        ("", "Seconda Divisione (regionale)"): "conjunto",
        ("", "Prima Divisione (regionale)"): "conjunto",
        ("", "Promozione Regionale"): "conjunto",
        ("", "Prima Categoria"): "conjunto",
        ("", "Promozione (dal 1967)"): "conjunto",
    },
    "ESP": {
        ("", "Primera Categoría Regional"): "conjunto",
        ("", "Campeonatos regionales de segunda categoría"): "conjunto",
        ("", "Regional Preferente"): "conjunto",
        ("", "Primera Categoría Regional (1943-1977)"): "conjunto",
        ("", "Segunda Categoría Regional (1943-1977)"): "conjunto",
    },
    "GER": {
        ("", "Bezirksklasse (1933-1945)"): "conjunto",
        ("", "2. Amateurliga (1950-1978)"): "conjunto",
        ("", "Bezirksliga (1950-1978)"): "conjunto",
        ("", "Landesliga (Bayern e Hessen)"): "conjunto",
        ("", "Landesliga (desde 1978)"): "conjunto",
        ("", "Bezirksoberliga (Bayern)"): "conjunto",
    },
    "GDR": {
        ("", "Bezirksklasse (RDA)"): "conjunto",
    },
    "FRA": {
        ("", "Promotion d'Honneur"): "conjunto",
    },
    "POR": {
        ("", "2ª Divisão Distrital"): "conjunto",
    },
    "BEL": {
        ("", "Eerste provinciale"): "conjunto",
        ("", "Tweede provinciale"): "conjunto",
        ("VLG", "Beker van Vlaanderen"): "em andamento",
    },
    "NED": {
        ("", "Eerste Klasse (amateur)"): "conjunto",
        ("", "Tweede Klasse"): "conjunto",
        ("", "Derde Klasse"): "conjunto",
        ("", "Vierde Klasse"): "conjunto",
    },
    "TUR": {
        ("", "Süper Amatör Lig"): "conjunto",
        ("", "1. Amatör Küme"): "conjunto",
        ("", "2. Amatör Küme"): "conjunto",
        ("", "Mahalli futbol ligleri"): "conjunto",
    },
    "GRE": {
        ("", "A' Katigoria EPS"): "conjunto",
        ("", "B' Katigoria EPS"): "conjunto",
        ("", "G' Katigoria EPS"): "conjunto",
        ("", "Kypello EPS"): "conjunto",
    },
    "TCH": {
        ("", "Krajské přebory (1949-1960)"): "conjunto",
        ("", "Mistrovství žup (1919-1924)"): "conjunto",
    },
    "CZE": {
        ("", "I. A třída"): "conjunto",
        ("", "I. B třída"): "conjunto",
        ("", "Okresní přebor"): "conjunto",
    },
    "POL": {
        ("", "Liga okręgowa (1957-1966)"): "conjunto",
        ("", "IV liga makroregionalna"): "conjunto",
        ("", "Klasa okręgowa"): "conjunto",
        ("", "V liga"): "conjunto",
        ("", "Klasa A"): "conjunto",
        ("", "Klasa B"): "conjunto",
        ("", "Klasa C"): "conjunto",
    },
    "NOR": {
        ("", "Kretsserier"): "conjunto",
    },
    "CRO": {
        ("", "Druga županijska nogometna liga"): "conjunto",
        ("", "Zonske lige (Hrvatska)"): "conjunto",
    },
    "SVN": {
        ("", "Medobčinske nogometne lige"): "conjunto",
        ("", "Slovenska conska liga"): "conjunto",
    },
    "CYP": {
        ("", "Protathlimata Topikon Omospondion STOK"): "conjunto",
    },
    "HUN": {
        ("", "Kerületi bajnokságok (MLSZ)"): "conjunto",
    },
    "SUI": {
        ("", "2. Liga (regional)"): "conjunto",
        ("", "3. Liga"): "conjunto",
    },
    "AUT": {
        ("", "Ligas do 6º nível dos Landesverbände"): "conjunto",
        ("", "Regionalliga Nord"): "em andamento",
        ("", "Regionalliga Süd"): "em andamento",
    },
    "SWE": {
        ("", "Division 4"): "conjunto",
    },
    "ROU": {
        ("", "Campionatul Regional"): "conjunto",
        ("", "Liga IV"): "conjunto",
        ("", "Liga V"): "conjunto",
    },
    "BUL": {
        ("", "A oblastna futbolna grupa"): "conjunto",
        ("", "B oblastna futbolna grupa"): "conjunto",
    },
    "UKR": {
        ("", "Chempionaty oblastei"): "conjunto",
    },
    "SRB": {
        ("", "Zonska liga"): "conjunto",
        ("", "Okružne lige"): "conjunto",
        ("", "Kupovi regionalnih fudbalskih saveza"): "conjunto",
    },
    "RUS": {
        ("", "Chempionaty subyektov Rossiyskoy Federatsii"): "conjunto",
    },
    "LVA": {
        ("", "Latvijas novadu futbola čempionāti"): "conjunto",
    },
    "BIH": {
        ("", "Zonske lige (Bosna i Hercegovina)"): "conjunto",
    },
    "FIN": {
        ("", "Nelonen"): "conjunto",
    },
    "MDA": {
        ("", "Campionatele raionale"): "conjunto",
    },
    "MKD": {
        ("", "Opštinski fudbalski ligi"): "conjunto",
        ("", "Opštinski fudbalski ligi (5. MFL)"): "conjunto",
    },
    "WAL": {
        ("", "Ligas regionais de 5º nível (até 2020)"): "conjunto",
    },
    "ENG": {
        ("", "Football League Regional Leagues 1939-40"): "conjunto",
    },
    "NIR": {
        ("", "NCL Premier"): "em andamento",
    },
    "MLT": {
        ("GOZ", "Gozo Third Division"): "sem fonte",
    },
    "ARG": {
        ("U", "Liga de Fútbol de Comodoro Rivadavia"): "conjunto",
        ("U", "Liga de Fútbol del Oeste del Chubut"): "conjunto",
        ("U", "Liga de Fútbol Valle del Chubut"): "conjunto",
        ("Q", "Liga de Fútbol del Neuquén"): "conjunto",
        ("R", "Liga de Fútbol de Bariloche"): "conjunto",
        ("R", "Liga de Fútbol de Río Colorado"): "conjunto",
        ("R", "Liga Deportiva Confluencia"): "conjunto",
        ("R", "Liga Regional de Fútbol Avellaneda"): "conjunto",
        ("R", "Liga Rionegrina de Fútbol"): "conjunto",
        ("Z", "Liga de Fútbol Centro de Santa Cruz"): "conjunto",
        ("Z", "Liga de Fútbol Norte de Santa Cruz"): "conjunto",
        ("Z", "Liga de Fútbol Sur de Santa Cruz"): "conjunto",
        ("Z", "Liga Cuenca Carbonífera"): "conjunto",
        ("V", "Liga Oficial de Fútbol Río Grande"): "conjunto",
        ("V", "Liga Ushuaiense de Fútbol"): "conjunto",
        ("L", "Liga Cultural de Fútbol (Santa Rosa)"): "conjunto",
        ("L", "Liga Pampeana de Fútbol"): "conjunto",
        ("L", "Liga Regional Sureña"): "conjunto",
        ("B", "Liga Ayacuchense de Fútbol"): "conjunto",
        ("B", "Liga Juarense de Fútbol"): "conjunto",
        ("B", "Liga Rauchense de Fútbol"): "conjunto",
        ("B", "Liga Tandilense de Fútbol"): "conjunto",
        ("B", "Liga Alvearense de Fútbol (Buenos Aires)"): "conjunto",
        ("B", "Liga de Fútbol de Las Flores"): "conjunto",
        ("B", "Liga Deportiva de Saladillo"): "conjunto",
        ("B", "Liga de Fútbol de Azul"): "conjunto",
        ("B", "Liga del Sur (Bahía Blanca)"): "conjunto",
        ("B", "Liga Balcarceña de Fútbol"): "conjunto",
        ("B", "Liga de Fútbol de Coronel Dorrego"): "conjunto",
        ("B", "Liga Pringles de Fútbol"): "conjunto",
        ("B", "Liga Regional de Fútbol (Coronel Suárez)"): "conjunto",
        ("B", "Liga de Equipos Unidos de Fútbol de Mar Chiquita"): "conjunto",
        ("B", "Liga Dolorense de Fútbol (Dolores)"): "conjunto",
        ("B", "Liga Madariaguense de Fútbol"): "conjunto",
        ("B", "Liga de Fútbol de General Villegas"): "conjunto",
        ("B", "Liga Lapridense de Fútbol"): "conjunto",
        ("B", "Liga Maipuense de Fútbol"): "conjunto",
        ("B", "Liga de Fútbol del Partido de la Costa"): "conjunto",
        ("B", "Liga de Fútbol de Villarino"): "conjunto",
        ("B", "Liga de Fútbol de General Alvarado"): "conjunto",
        ("B", "Liga Necochense de Fútbol"): "conjunto",
        ("B", "Liga de Fútbol de Olavarría"): "conjunto",
        ("B", "Liga Pehuajense de Fútbol"): "conjunto",
        ("B", "Liga de Fútbol del Oeste (Rivadavia)"): "conjunto",
        ("B", "Liga Deportiva de Bolívar"): "conjunto",
        ("B", "Liga Trenquelauquense de Fútbol"): "conjunto",
        ("B", "Liga Regional Tresarroyense de Fútbol"): "conjunto",
        ("B", "Liga Cultural Deportiva (Tres Lomas)"): "conjunto",
        ("B", "Liga Veinticinqueña de Fútbol (Buenos Aires)"): "conjunto",
        ("B", "Liga Marplatense de Fútbol"): "conjunto",
        ("B", "Liga Deportiva de General Arenales"): "conjunto",
        ("B", "Liga Deportiva de Chacabuco"): "conjunto",
        ("B", "Liga Deportiva del Oeste (Junín)"): "conjunto",
        ("B", "Liga Bragadense de Fútbol"): "conjunto",
        ("B", "Liga Casarense de Fútbol"): "conjunto",
        ("B", "Liga Chascomunense de Fútbol"): "conjunto",
        ("B", "Liga Escobarense de Fútbol"): "conjunto",
        ("B", "Liga Amateur Platense de Fútbol"): "conjunto",
        ("B", "Liga Amateur de Deportes (Lincoln)"): "conjunto",
        ("B", "Liga Lobense de Fútbol"): "conjunto",
        ("B", "Liga Toldense de Fútbol"): "conjunto",
        ("B", "Liga Lujanense de Fútbol"): "conjunto",
        ("B", "Liga Nuevejuliense de Fútbol"): "conjunto",
        ("B", "Liga Pilarense de Fútbol"): "conjunto",
        ("B", "Liga Deportiva Central Vedia"): "conjunto",
        ("B", "Liga de Fútbol de Pergamino"): "conjunto",
        ("B", "Liga Deportiva de Salto"): "conjunto",
        ("B", "Liga Nicoleña de Fútbol"): "conjunto",
        ("B", "Liga Zarateña de Fútbol"): "conjunto",
        ("B", "Liga Deportiva de Colón"): "conjunto",
        ("B", "Liga Deportiva de Fútbol (Rojas)"): "conjunto",
        ("B", "Liga de Fútbol de Arrecifes"): "conjunto",
        ("B", "Liga de Fútbol de Baradero"): "conjunto",
        ("B", "Liga Campanense de Fútbol"): "conjunto",
        ("B", "Liga Chivilcoyana de Fútbol"): "conjunto",
        ("B", "Liga Mercedina de Fútbol"): "conjunto",
        ("B", "Liga Deportiva de San Antonio de Areco"): "conjunto",
        ("B", "Liga Deportiva Sampedrina"): "conjunto",
        ("B", "Liga Metropolitana de Fútbol de San Vicente"): "conjunto",
        ("B", "Liga Costera del Río de la Plata"): "conjunto",
        ("B", "Liga Deportiva de Carmen de Areco"): "conjunto",
        ("M", "Liga Alvearense de Fútbol (Mendoza)"): "conjunto",
        ("M", "Liga de Fútbol de Tunuyán"): "conjunto",
        ("M", "Liga Independiente de Fútbol Amateur"): "conjunto",
        ("M", "Liga Mendocina de Fútbol"): "conjunto",
        ("M", "Liga Rivadaviense de Fútbol"): "conjunto",
        ("M", "Liga Sancarlina de Fútbol"): "conjunto",
        ("M", "Liga Sanrafaelina de Fútbol"): "conjunto",
        ("M", "Liga Tupungatina de Fútbol"): "conjunto",
        ("J", "Liga Calingastina de Fútbol"): "conjunto",
        ("J", "Liga Caucetera San Martiniana de Fútbol"): "conjunto",
        ("J", "Liga de Fútbol de Albardón-Angaco"): "conjunto",
        ("J", "Liga de Fútbol de Santa Lucía"): "conjunto",
        ("J", "Liga Iglesiana de Fútbol"): "conjunto",
        ("J", "Liga Jachallera de Fútbol"): "conjunto",
        ("J", "Liga Sanjuanina de Fútbol"): "conjunto",
        ("J", "Liga Sarmientina de Fútbol"): "conjunto",
        ("J", "Liga Vallista de Fútbol"): "conjunto",
        ("J", "Liga Veinticinqueña de Fútbol (San Juan)"): "conjunto",
        ("D", "Liga de Fútbol de Villa Mercedes"): "conjunto",
        ("D", "Liga de Fútbol del Norte Puntano"): "conjunto",
        ("D", "Liga Futbolística y Deportiva Valle del Conlara"): "conjunto",
        ("D", "Liga Sanluiseña de Fútbol"): "conjunto",
        ("K", "Liga Andalgalense de Fútbol"): "conjunto",
        ("K", "Liga Belenista de Fútbol"): "conjunto",
        ("K", "Liga Catamarqueña de Fútbol"): "conjunto",
        ("K", "Liga Chacarera de Fútbol"): "conjunto",
        ("K", "Liga de Fútbol del Departamento de Santa Rosa"): "conjunto",
        ("K", "Liga Departamental de Fútbol de Pomán"): "conjunto",
        ("K", "Liga Departamental de Fútbol de Recreo"): "conjunto",
        ("K", "Liga Fiambalense de Fútbol"): "conjunto",
        ("K", "Liga Santamariana de Fútbol"): "conjunto",
        ("K", "Liga Tinogasteña de Fútbol"): "conjunto",
        ("X", "Liga Bellvillense de Fútbol"): "conjunto",
        ("X", "Liga Cordobesa de Fútbol"): "conjunto",
        ("X", "Liga Cruzdelejeña de Fútbol"): "conjunto",
        ("X", "Liga Departamental de Fútbol de Punilla"): "conjunto",
        ("X", "Liga Dolorense de Fútbol (Villa Dolores)"): "conjunto",
        ("X", "Liga Independiente de Fútbol (Oncativo)"): "conjunto",
        ("X", "Liga Ischilín de Fútbol"): "conjunto",
        ("X", "Liga Regional Colón (Jesús María)"): "conjunto",
        ("X", "Liga Regional de Fútbol de Canals"): "conjunto",
        ("X", "Liga Regional de Fútbol de Laboulaye"): "conjunto",
        ("X", "Liga Regional de Fútbol de Río Cuarto"): "conjunto",
        ("X", "Liga Regional de Fútbol del Sur (Corral de Bustos)"): "conjunto",
        ("X", "Liga Regional de Fútbol Doctor Adrián Beccar Varela"): "conjunto",
        ("X", "Liga Regional de Fútbol General Roca"): "conjunto",
        ("X", "Liga Regional de Fútbol San Alberto"): "conjunto",
        ("X", "Liga Regional de Fútbol San Francisco"): "conjunto",
        ("X", "Liga Regional Riotercerense de Fútbol"): "conjunto",
        ("X", "Liga Villamariense de Fútbol"): "conjunto",
        ("F", "Liga Aimogasteña de Fútbol"): "conjunto",
        ("F", "Liga Chileciteña de Fútbol"): "conjunto",
        ("F", "Liga Cultural y Deportiva (Los Llanos)"): "conjunto",
        ("F", "Liga de Fútbol del Oeste Riojano"): "conjunto",
        ("F", "Liga de Fútbol del Sur Riojano"): "conjunto",
        ("F", "Liga Riojana de Fútbol"): "conjunto",
        ("G", "Liga Añatuyense de Fútbol"): "conjunto",
        ("G", "Liga Copeña de Fútbol"): "conjunto",
        ("G", "Liga Cultural de Fútbol de Frías"): "conjunto",
        ("G", "Liga de Fútbol del Noroeste Santiagueño"): "conjunto",
        ("G", "Liga Loretana de Fútbol"): "conjunto",
        ("G", "Liga Pellegrinense de Fútbol"): "conjunto",
        ("G", "Liga Quimilense de Fútbol"): "conjunto",
        ("G", "Liga Santiagueña de Fútbol"): "conjunto",
        ("G", "Liga Termense de Fútbol"): "conjunto",
        ("Y", "Liga del Ramal Jujeña de Fútbol"): "conjunto",
        ("Y", "Liga Departamental de Fútbol de El Carmen"): "conjunto",
        ("Y", "Liga Jujeña de Fútbol"): "conjunto",
        ("Y", "Liga Puneña de Fútbol"): "conjunto",
        ("Y", "Liga Quebradeña de Fútbol"): "conjunto",
        ("Y", "Liga Regional Jujeña de Fútbol"): "conjunto",
        ("A", "Liga Anteña de Fútbol"): "conjunto",
        ("A", "Liga de Fútbol del Valle de Lerma"): "conjunto",
        ("A", "Liga Calchaquí de Fútbol"): "conjunto",
        ("A", "Liga de Fútbol de Rosario de la Frontera"): "conjunto",
        ("A", "Liga Departamental de Fútbol General San Martín"): "conjunto",
        ("A", "Liga Güemense de Fútbol"): "conjunto",
        ("A", "Liga Metanense de Fútbol"): "conjunto",
        ("A", "Liga Regional de Fútbol del Bermejo"): "conjunto",
        ("A", "Liga Salteña de Fútbol"): "conjunto",
        ("T", "Liga Tucumana de Fútbol"): "conjunto",
        ("H", "Asociación de Fútbol del Oeste Chaqueño"): "conjunto",
        ("H", "Liga Chaqueña de Fútbol"): "conjunto",
        ("H", "Liga de Fútbol del Noroeste Chaqueño"): "conjunto",
        ("H", "Liga de Fútbol del Norte (Chaco)"): "conjunto",
        ("H", "Liga Deportiva y Cultural Las Palmas"): "conjunto",
        ("H", "Liga Quitilipense de Fútbol"): "conjunto",
        ("H", "Liga Regional de Fútbol (Machagai)"): "conjunto",
        ("H", "Liga Saenzpeñense de Fútbol"): "conjunto",
        ("W", "Liga Bellavistense de Fútbol"): "conjunto",
        ("W", "Liga Correntina de Fútbol"): "conjunto",
        ("W", "Liga Cruceña de Fútbol"): "conjunto",
        ("W", "Liga de Fútbol General Belgrano"): "conjunto",
        ("W", "Liga Deportiva Casereña General San Martín"): "conjunto",
        ("W", "Liga Esquinense de Fútbol"): "conjunto",
        ("W", "Liga Goyana de Fútbol"): "conjunto",
        ("W", "Liga Ituzaingueña de Fútbol"): "conjunto",
        ("W", "Liga Libreña de Fútbol General Madariaga"): "conjunto",
        ("W", "Liga Mercedeña de Fútbol"): "conjunto",
        ("W", "Liga Saladeña de Fútbol"): "conjunto",
        ("W", "Liga Santotomeña de Fútbol"): "conjunto",
        ("W", "Liga Sauceña de Fútbol"): "conjunto",
        ("W", "Liga Virasoreña de Fútbol"): "conjunto",
        ("P", "Liga Clorindense de Fútbol"): "conjunto",
        ("P", "Liga de Fútbol de Laguna Blanca"): "conjunto",
        ("P", "Liga de Fútbol del Centro (Formosa)"): "conjunto",
        ("P", "Liga de Fútbol del Sur (Formosa)"): "conjunto",
        ("P", "Liga Formoseña de Fútbol"): "conjunto",
        ("P", "Liga Piranense de Fútbol"): "conjunto",
        ("N", "Liga Apostoleña de Fútbol"): "conjunto",
        ("N", "Liga de Fútbol de Eldorado"): "conjunto",
        ("N", "Liga Posadeña de Fútbol"): "conjunto",
        ("N", "Liga Regional de Fútbol de Iguazú"): "conjunto",
        ("N", "Liga Regional de Fútbol de Puerto Rico"): "conjunto",
        ("N", "Liga Regional de Fútbol Nordeste Argentino"): "conjunto",
        ("N", "Liga Regional Obereña de Fútbol"): "conjunto",
        ("E", "Liga Concordiense de Fútbol"): "conjunto",
        ("E", "Liga de Fútbol de Chajarí"): "conjunto",
        ("E", "Liga de Fútbol de Concepción del Uruguay"): "conjunto",
        ("E", "Liga de Fútbol de Paraná Campaña"): "conjunto",
        ("E", "Liga Departamental de Fútbol de Gualeguaychú"): "conjunto",
        ("E", "Liga Departamental de Fútbol de Colón"): "conjunto",
        ("E", "Liga Departamental de Fútbol de Gualeguay"): "conjunto",
        ("E", "Liga Diamantina de Fútbol"): "conjunto",
        ("E", "Liga Federaense de Fútbol"): "conjunto",
        ("E", "Liga Federalense de Fútbol"): "conjunto",
        ("E", "Liga Felicianense de Fútbol"): "conjunto",
        ("E", "Liga Paceña de Fútbol"): "conjunto",
        ("E", "Liga Paranaense de Fútbol"): "conjunto",
        ("E", "Liga Regional de Fútbol de Basavilbaso"): "conjunto",
        ("E", "Liga Santaelenense de Fútbol"): "conjunto",
        ("E", "Liga Villaguayense de Fútbol"): "conjunto",
        ("E", "Liga Departamental de Fútbol de Nogoyá"): "conjunto",
        ("E", "Liga Victoriense de Fútbol"): "conjunto",
        ("E", "Liga Departamental de Fútbol de Rosario del Tala"): "conjunto",
        ("S", "Asociación Rosarina de Fútbol"): "conjunto",
        ("S", "Liga Cañadense de Fútbol"): "conjunto",
        ("S", "Liga Casildense de Fútbol"): "conjunto",
        ("S", "Liga de Fútbol Regional del Sud"): "conjunto",
        ("S", "Liga Departamental de Fútbol San Martín"): "conjunto",
        ("S", "Liga Deportiva del Sur (Alcorta)"): "conjunto",
        ("S", "Liga Esperancina de Fútbol"): "conjunto",
        ("S", "Liga Galvense de Fútbol"): "conjunto",
        ("S", "Liga Interprovincial de Fútbol Dr. Ramón Pereyra"): "conjunto",
        ("S", "Liga Ocampense de Fútbol"): "conjunto",
        ("S", "Liga Rafaelina de Fútbol"): "conjunto",
        ("S", "Liga Reconquistense de Fútbol"): "conjunto",
        ("S", "Liga Regional Ceresina de Fútbol"): "conjunto",
        ("S", "Liga Regional Paivense de Fútbol"): "conjunto",
        ("S", "Liga Regional Sanlorencina de Fútbol"): "conjunto",
        ("S", "Liga Regional Totorense de Fútbol"): "conjunto",
        ("S", "Liga Santafesina de Fútbol"): "conjunto",
        ("S", "Liga Venadense de Fútbol"): "conjunto",
        ("S", "Liga Verense de Fútbol"): "conjunto",
        ("B", "Unión Regional Deportiva"): "conjunto",
        ("E", "Unión Deportiva de Ligas (Nogoyá-Tala-Victoria)"): "conjunto",
        ("", "Torneo Argentino del Interior"): "em andamento",
    },
    "PAR": {
        ("1", "Liga Beleana de Fútbol"): "conjunto",
        ("1", "Liga Concepcionera de Fútbol"): "conjunto",
        ("1", "Liga Deportiva Vallemí"): "conjunto",
        ("1", "Liga Horqueteña de Fútbol"): "conjunto",
        ("1", "Liga Loreteña de Fútbol"): "conjunto",
        ("1", "Liga Ybyyauense de Fútbol"): "conjunto",
        ("1", "Liga Itacueña de Fútbol"): "conjunto",
        ("1", "Liga Deportiva Barreteña de Fútbol"): "conjunto",
        ("1", "Liga Deportiva de Arroyito"): "conjunto",
        ("2", "Liga Aguaray de Fútbol"): "conjunto",
        ("2", "Liga Deportiva Capiibary"): "conjunto",
        ("2", "Liga Deportiva de Choré"): "conjunto",
        ("2", "Liga Deportiva de Guayaybí"): "conjunto",
        ("2", "Liga Deportiva General Resquín"): "conjunto",
        ("2", "Liga Deportiva Yataity del Norte"): "conjunto",
        ("2", "Liga Deportiva Yrybucuá"): "conjunto",
        ("2", "Liga General Aquino de Fútbol"): "conjunto",
        ("2", "Liga Germanina de Deportes"): "conjunto",
        ("2", "Liga Residenta de Fútbol"): "conjunto",
        ("2", "Liga Rosarina de Deportes"): "conjunto",
        ("2", "Liga Sampedrana de Deportes"): "conjunto",
        ("2", "Liga Santaniana de Deportes"): "conjunto",
        ("2", "Liga Santarroseña de Deportes"): "conjunto",
        ("2", "Liga Tacuateña de Deportes"): "conjunto",
        ("2", "Liga 25 de Diciembre de Deportes"): "conjunto",
        ("2", "Liga Social Cultural y Deportiva Liberación"): "conjunto",
        ("2", "Liga Deportiva San Vicente"): "conjunto",
        ("2", "Liga Unionense de Fútbol"): "conjunto",
        ("3", "Liga Alteña de Fútbol"): "conjunto",
        ("3", "Liga Arroyense de Fútbol"): "conjunto",
        ("3", "Liga Atyreña de Deportes"): "conjunto",
        ("3", "Liga Barrereña de Deportes"): "conjunto",
        ("3", "Liga Caacupeña de Deportes"): "conjunto",
        ("3", "Liga Caraguatay de Deportes"): "conjunto",
        ("3", "Liga Isla Pucú de Deportes"): "conjunto",
        ("3", "Liga de Fútbol San Bernardino"): "conjunto",
        ("3", "Liga Primero de Marzo de Deportes"): "conjunto",
        ("3", "Liga Deportiva del Yhaguy"): "conjunto",
        ("3", "Liga Deportiva Nueva Colombia"): "conjunto",
        ("3", "Liga Deportiva Piribebuy"): "conjunto",
        ("3", "Liga San José Obrero"): "conjunto",
        ("3", "Liga Emboscadeña de Deportes"): "conjunto",
        ("3", "Liga Juandemenina de Deportes"): "conjunto",
        ("3", "Liga Deportiva Lomagrandense"): "conjunto",
        ("3", "Liga Tobateña de Deportes"): "conjunto",
        ("4", "Liga Azucarera de Fútbol"): "conjunto",
        ("4", "Liga Borjeña de Fútbol"): "conjunto",
        ("4", "Liga Deportiva General Eugenio A. Garay"): "conjunto",
        ("4", "Liga Deportiva José Fassardi"): "conjunto",
        ("4", "Liga Deportiva de Mauricio José Troche"): "conjunto",
        ("4", "Liga Deportiva Paso Yobai"): "conjunto",
        ("4", "Liga Guaireña de Fútbol"): "conjunto",
        ("4", "Liga Independencia de Fútbol"): "conjunto",
        ("4", "Liga Itapeña de Fútbol"): "conjunto",
        ("4", "Liga de Fútbol de Iturbe"): "conjunto",
        ("4", "Liga Deportiva de Ybytyruzú"): "conjunto",
        ("5", "Liga Caaguazú de Fútbol"): "conjunto",
        ("5", "Liga de Fútbol Dr. Cecilio Báez"): "conjunto",
        ("5", "Liga Deportiva 3 de Febrero"): "conjunto",
        ("5", "Liga Deportiva Agro-Yguazú"): "conjunto",
        ("5", "Liga Deportiva Campo 9"): "conjunto",
        ("5", "Liga Deportiva de Carayao"): "conjunto",
        ("5", "Liga Deportiva Yhuense"): "conjunto",
        ("5", "Liga Deportiva La Pastora"): "conjunto",
        ("5", "Liga Deportiva de Pastoreo"): "conjunto",
        ("5", "Liga Deportiva San Joaquín"): "conjunto",
        ("5", "Liga Ocampeña de Deportes"): "conjunto",
        ("5", "Liga Ovetense de Fútbol"): "conjunto",
        ("5", "Liga Repatriación de Fútbol"): "conjunto",
        ("5", "Liga Sanjosiana de Deportes"): "conjunto",
        ("5", "Liga Santarroseña de Fútbol"): "conjunto",
        ("5", "Liga Deportiva Tembiaporã"): "conjunto",
        ("5", "Liga Vaquería de Fútbol"): "conjunto",
        ("5", "Liga Deportiva Simón Bolívar"): "conjunto",
        ("5", "Liga Toledense de Deportes"): "conjunto",
        ("5", "Liga Londinense de Fútbol"): "conjunto",
        ("6", "Liga 3 de Mayo de Fútbol"): "conjunto",
        ("6", "Liga Abaiense de Fútbol"): "conjunto",
        ("6", "Liga Buenavisteña de Fútbol"): "conjunto",
        ("6", "Liga Caazapeña de Fútbol"): "conjunto",
        ("6", "Liga de Fútbol Gobernador Rivera"): "conjunto",
        ("6", "Liga Deportiva General H. Morínigo"): "conjunto",
        ("6", "Liga Yegreña de Fútbol"): "conjunto",
        ("6", "Liga Yuteña de Fútbol"): "conjunto",
        ("6", "Liga Tavaiense de Fútbol"): "conjunto",
        ("6", "Liga Soseña de Fútbol"): "conjunto",
        ("7", "Liga Alto Paraná de Fútbol"): "conjunto",
        ("7", "Liga Alto Verá de Fútbol"): "conjunto",
        ("7", "Liga Artigueña de Fútbol"): "conjunto",
        ("7", "Liga Carlense de Fútbol"): "conjunto",
        ("7", "Liga Deportiva Cambyretá"): "conjunto",
        ("7", "Liga Deportiva Capitán Meza"): "conjunto",
        ("7", "Liga Deportiva María Auxiliadora"): "conjunto",
        ("7", "Liga de Fútbol General José María Delgado"): "conjunto",
        ("7", "Liga Deportiva Otañense de Fútbol"): "conjunto",
        ("7", "Liga Domingo Robledo de Fútbol"): "conjunto",
        ("7", "Liga Edelira de Deportes"): "conjunto",
        ("7", "Liga Encarnacena de Fútbol"): "conjunto",
        ("7", "Liga Frameña de Fútbol"): "conjunto",
        ("7", "Liga Itapúa Poty de Fútbol"): "conjunto",
        ("7", "Liga Sancosmeña de Deportes"): "conjunto",
        ("7", "Liga Tacuary de Deportes"): "conjunto",
        ("7", "Liga Tebicuary de Fútbol"): "conjunto",
        ("7", "Liga Deportiva José Leandro Oviedo"): "conjunto",
        ("7", "Liga Deportiva San Rafael del Paraná"): "conjunto",
        ("7", "Liga Deportiva Nueva Alborada"): "conjunto",
        ("8", "Liga Ignaciana de Deportes"): "conjunto",
        ("8", "Liga Misionera de Fútbol"): "conjunto",
        ("8", "Liga Misionera del Sur"): "conjunto",
        ("8", "Liga Deportiva Yasyretá"): "conjunto",
        ("8", "Liga Deportiva Santa María de Fe"): "conjunto",
        ("9", "Liga Acahaiense de Fútbol"): "conjunto",
        ("9", "Liga Agrícola de Fútbol"): "conjunto",
        ("9", "Liga Caapuqueña de Deportes"): "conjunto",
        ("9", "Liga Carapegueña de Fútbol"): "conjunto",
        ("9", "Liga Colmenense de Fútbol"): "conjunto",
        ("9", "Liga Mbuyapeyense de Fútbol"): "conjunto",
        ("9", "Liga Pirayuense de Deportes"): "conjunto",
        ("9", "Liga Quiindyense de Fútbol"): "conjunto",
        ("9", "Liga Quyquyense de Fútbol"): "conjunto",
        ("9", "Liga Regional de Fútbol Paraguarí"): "conjunto",
        ("9", "Liga Sapuqueña de Fútbol"): "conjunto",
        ("9", "Liga Tebicuarymiense de Fútbol"): "conjunto",
        ("9", "Liga Yaguaronina de Deportes"): "conjunto",
        ("9", "Liga Ybytymiense de Fútbol"): "conjunto",
        ("9", "Liga Roquegonzaleña de Fútbol"): "conjunto",
        ("9", "Liga Deportiva Caballerense"): "conjunto",
        ("9", "Liga Mariantoniense de Fútbol"): "conjunto",
        ("10", "Liga Ka'arendy de Fútbol"): "conjunto",
        ("10", "Liga Deportiva del Norte"): "conjunto",
        ("10", "Liga Deportiva Paranaense"): "conjunto",
        ("10", "Liga Franqueña de Fútbol"): "conjunto",
        ("10", "Liga Hernandariense de Fútbol"): "conjunto",
        ("10", "Liga Itakyry de Deportes"): "conjunto",
        ("10", "Liga Minguera de Fútbol"): "conjunto",
        ("10", "Liga Minga Porá de Deportes"): "conjunto",
        ("10", "Liga Ñacundayense de Fútbol"): "conjunto",
        ("10", "Liga Oleariense de Fútbol"): "conjunto",
        ("10", "Liga Santarriteña de Fútbol"): "conjunto",
        ("10", "Liga Yguazú de Fútbol"): "conjunto",
        ("11", "Liga Deportiva Capiateña de Fútbol"): "conjunto",
        ("11", "Liga Central de Deportes"): "conjunto",
        ("11", "Liga Deportiva de Nueva Italia"): "conjunto",
        ("11", "Liga Deportiva de Fernando de la Mora"): "conjunto",
        ("11", "Liga Deportiva Julián Augusto Saldivar"): "conjunto",
        ("11", "Liga Deportiva de Mariano Roque Alonso"): "conjunto",
        ("11", "Liga Deportiva Ypané"): "conjunto",
        ("11", "Liga Itaugüeña de Fútbol"): "conjunto",
        ("11", "Liga Iteña de Deportes"): "conjunto",
        ("11", "Liga Lambareña de Fútbol"): "conjunto",
        ("11", "Liga Limpeña de Fútbol"): "conjunto",
        ("11", "Liga Luqueña de Fútbol"): "conjunto",
        ("11", "Liga Regional Aregueña de Fútbol"): "conjunto",
        ("11", "Liga Regional de Fútbol Ypacaraí"): "conjunto",
        ("11", "Liga Regional del Sud de Fútbol"): "conjunto",
        ("11", "Liga Sanlorenzana de Fútbol"): "conjunto",
        ("11", "Liga Villetana de Fútbol"): "conjunto",
        ("12", "Liga Alberdeña de Fútbol"): "conjunto",
        ("12", "Liga Ganadera de Fútbol"): "conjunto",
        ("12", "Liga Pilarense de Fútbol"): "conjunto",
        ("12", "Liga Humaiteña de Fútbol"): "conjunto",
        ("13", "Liga Badeña de Deportes"): "conjunto",
        ("13", "Liga Bellavisteña de Fútbol"): "conjunto",
        ("13", "Liga Deportiva del Amambay"): "conjunto",
        ("13", "Liga Deportiva Cerro Corá"): "conjunto",
        ("13", "Liga Deportiva Karapaiense de Fútbol"): "conjunto",
        ("13", "Liga Deportiva Zanjapyteña de Fútbol"): "conjunto",
        ("14", "Liga Curuguateña de Fútbol"): "conjunto",
        ("14", "Liga Deportiva Canindeyú"): "conjunto",
        ("14", "Liga General Bernardino Caballero"): "conjunto",
        ("14", "Liga Deportiva Nueva Esperanza"): "conjunto",
        ("14", "Liga Deportiva Salto del Guairá"): "conjunto",
        ("14", "Liga Maracaná de Fútbol"): "conjunto",
        ("14", "Liga Mbaracayuense de Deportes"): "conjunto",
        ("14", "Liga Yasy Cañy de Fútbol"): "conjunto",
        ("14", "Liga Ygatimiense de Deportes"): "conjunto",
        ("14", "Liga Deportiva Corpus Christi"): "conjunto",
        ("14", "Liga Yvypytãense de Deportes"): "conjunto",
        ("15", "Liga Chiveto González"): "conjunto",
        ("15", "Liga Irala Fernández"): "conjunto",
        ("15", "Liga Benjamín Aceval de Fútbol"): "conjunto",
        ("15", "Liga Deportiva José Gaspar de Francia"): "conjunto",
        ("15", "Liga Villahayense de Fútbol"): "conjunto",
        ("15", "Liga Pinasqueña de Deportes"): "conjunto",
        ("15", "Liga Deportiva Campo Aceval"): "conjunto",
        ("16", "Liga Bahianegrense de Fútbol"): "conjunto",
        ("16", "Liga Deportiva Carmelo Peralta"): "conjunto",
        ("16", "Liga Deportiva Casadeña"): "conjunto",
        ("16", "Liga Guaraniense de Fútbol"): "conjunto",
        ("16", "Liga Olimpeña de Fútbol"): "conjunto",
        ("16", "Liga Deportiva Sastreña"): "conjunto",
        ("19", "Liga Deportiva Boquerón"): "conjunto",
        ("19", "Liga Deportiva Defensores del Chaco"): "conjunto",
        ("19", "Liga Deportiva Aborígenes del Chaco Central"): "conjunto",
        ("19", "Liga Deportiva Loma Platense"): "conjunto",
    },
    "BOL": {
        ("L", "Primera B de la Asociación de Fútbol de La Paz"): "sem fonte",
        ("L", "Primera de Ascenso de la Asociación de Fútbol de La Paz"): "sem fonte",
        ("S", "Primera B de la Asociación Cruceña de Fútbol"): "sem fonte",
        ("S", "Primera de Ascenso de la Asociación Cruceña de Fútbol"): "sem fonte",
        ("C", "Primera B de la Asociación de Fútbol Cochabamba"): "sem fonte",
        ("C", "Primera de Ascenso de la Asociación de Fútbol Cochabamba"): "sem fonte",
        ("H", "Primera B de la Asociación Chuquisaqueña de Fútbol"): "sem fonte",
        ("H", "Primera de Ascenso de la Asociación Chuquisaqueña de Fútbol"): "sem fonte",
        ("T", "Primera B de la Asociación Tarijeña de Fútbol"): "sem fonte",
        ("T", "Primera de Ascenso de la Asociación Tarijeña de Fútbol"): "sem fonte",
        ("L", "Torneo Interprovincial de la Asociación de Fútbol de La Paz"): "sem fonte",
        ("S", "Torneo Interprovincial de la Asociación de Fútbol de Santa Cruz"): "sem fonte",
        ("C", "Torneo Interprovincial de la Asociación de Fútbol de Cochabamba"): "sem fonte",
        ("O", "Torneo Interprovincial de la Asociación de Fútbol de Oruro"): "sem fonte",
        ("P", "Torneo Interprovincial de la Asociación de Fútbol de Potosí"): "sem fonte",
        ("H", "Torneo Interprovincial de la Asociación de Fútbol de Chuquisaca"): "sem fonte",
        ("T", "Torneo Interprovincial de la Asociación de Fútbol de Tarija"): "sem fonte",
        ("B", "Torneo Interprovincial de la Asociación de Fútbol de Beni"): "sem fonte",
        ("N", "Torneo Interprovincial de la Asociación de Fútbol de Pando"): "sem fonte",
    },
    "PER": {
        ("LMA", "Liga Mayor de Fútbol de Lima"): "aguarda decisão",
    },
    "SDN": {
        ("", "Sudan Local Leagues"): "conjunto",
    },
    "MAR": {
        ("", "Division Excellence des Ligues Régionales"): "conjunto",
    },
    "ALG": {
        ("", "Régionale 2"): "conjunto",
    },
    "RSA": {
        ("", "SAFA Regional League"): "conjunto",
        ("", "LFA Super League"): "conjunto",
    },
    "TAN": {
        ("", "Ligi ya Mkoa"): "conjunto",
    },
    "ANG": {
        ("", "Campeonatos Distritais de Angola"): "conjunto",
    },
    "COD": {
        ("", "Division 1 des Ententes Urbaines"): "conjunto",
        ("", "Division 2 des Ententes Urbaines"): "conjunto",
    },
    "MLI": {
        ("", "Divisions Régionales Inférieures"): "conjunto",
    },
    "CIV": {
        ("", "Division Régionale"): "conjunto",
        ("", "Championnat de District"): "conjunto",
    },
    "CMR": {
        ("", "Ligues Départementales"): "conjunto",
    },
    "ZAM": {
        ("", "Zambian Division Three"): "conjunto",
    },
    "MOZ": {
        ("", "Campeonatos Distritais de Moçambique"): "conjunto",
    },
    "SWZ": {
        ("", "Eswatini Regional Promotion Leagues"): "conjunto",
    },
    "GHA": {
        ("", "Division Three League"): "conjunto",
    },
    "TOG": {
        ("", "Championnats des Ligues Régionales"): "conjunto",
    },
    "UGA": {
        ("", "Second Division"): "conjunto",
        ("", "District Division One Leagues"): "conjunto",
        ("", "District Division Two Leagues"): "conjunto",
    },
    "BFA": {
        ("", "Championnats des Ligues Régionales"): "conjunto",
    },
    "BEN": {
        ("", "Championnats des Ligues Régionales et Départementales"): "conjunto",
    },
    "SLE": {
        ("", "SLFA Division Two"): "conjunto",
        ("", "District Second Divisions"): "conjunto",
    },
    "LBR": {
        ("", "LFA Fourth Division"): "conjunto",
    },
    "GAB": {
        ("", "Championnats Provinciaux du Gabon"): "conjunto",
    },
    "CTA": {
        ("", "Ligues Régionales de Centrafrique"): "conjunto",
    },
    "CHA": {
        ("", "Ligues Provinciales du Tchad"): "conjunto",
    },
    "ZIM": {
        ("", "Zimbabwe Division Three"): "conjunto",
    },
    "NAM": {
        ("", "Namibia Third Division"): "conjunto",
    },
    "MWI": {
        ("", "Regional Football League Division One"): "conjunto",
    },
    "LES": {
        ("", "Lesotho District Leagues"): "conjunto",
    },
    "BDI": {
        ("", "Troisième Division"): "conjunto",
    },
    "MAD": {
        ("", "Division 2 des ligues régionales"): "conjunto",
    },
    "MRI": {
        ("", "Mauritius Regional Leagues"): "conjunto",
        ("", "Mauritius Regional Leagues Division 2"): "conjunto",
    },
    "EGY": {
        ("BAHARY", "Bahary League"): "sem fonte",
    },
    "IDN": {
        ("", "I-League Cup"): "em andamento",
    },
    "QAT": {
        ("", "Qatar Stars League 3"): "em andamento",
    },
    "PRK": {
        ("", "DPR Korea Football League 2"): "sem fonte",
        ("", "DPR Korea Football League 3"): "sem fonte",
    },
    "IND": {
        ("", "Indian State Leagues"): "conjunto",
    },
    "UZB": {
        ("", "Viloyat chempionatlari"): "conjunto",
    },
    "JPN": {
        ("", "Prefectural Leagues"): "conjunto",
        ("", "Regional Leagues Division 2"): "conjunto",
    },
    "IRN": {
        ("", "Provincial leagues"): "conjunto",
    },
    "CHN": {
        ("", "Chinese provincial amateur leagues"): "conjunto",
    },
    "AFG": {
        ("", "Afghanistan Provincial Leagues"): "conjunto",
    },
    "BHU": {
        ("", "Dzongkhag Leagues"): "conjunto",
    },
    "MYA": {
        ("", "State and Region Leagues"): "conjunto",
    },
    "PAN": {
        ("", "Ligas Distritoriales de Panamá"): "conjunto",
    },
    "HAI": {
        ("", "Championnats des ligues régionales"): "conjunto",
    },
    "NCA": {
        ("", "Ascenso Departamental"): "conjunto",
    },
    "LCA": {
        ("", "Saint Lucia District Leagues"): "conjunto",
    },
    "VIN": {
        ("", "Saint Vincent Regional Leagues"): "conjunto",
    },
    "SLV": {
        ("", "Liga Mayor de Fútbol Aficionado"): "conjunto",
        ("", "Liga de Ascenso de Fútbol de El Salvador"): "em andamento",
    },
    "HON": {
        ("", "Liga Intermedia de Honduras"): "sem fonte",
    },
    "MEX": {
        ("", "Premier A"): "em andamento",
    },
    "CAN": {
        ("", "Prairies Premier League"): "em andamento",
    },
    "KIR": {
        ("", "KIFF Pro League"): "em andamento",
        ("", "KIFF Pro League League 2"): "em andamento",
    },
    "VAN": {
        ("SEE", "Shefa Football League"): "sem fonte",
        ("TAE", "Tafea Football League"): "sem fonte",
        ("SAM", "Sanma Football League"): "sem fonte",
        ("MAP", "Malampa Football League"): "sem fonte",
        ("PAM", "Penama Football League"): "sem fonte",
        ("TOB", "Torba Football League"): "sem fonte",
        ("LUG", "Luganville Football League"): "sem fonte",
        ("LUG", "Luganville First Division"): "sem fonte",
    },
    "SOL": {
        ("CT", "HFA Division One"): "sem fonte",
        ("CT", "HFA Division Two"): "sem fonte",
        ("", "Provincial FA leagues"): "conjunto",
    },
    "NZL": {
        ("CAN", "Canterbury Championship League"): "sem fonte",
        ("NSN", "Nelson Bays Division 2"): "sem fonte",
        ("MBH", "Marlborough Division 1"): "sem fonte",
        ("SCA", "South Canterbury Division 1"): "sem fonte",
        ("OTA", "Otago Division 1"): "sem fonte",
        ("STL", "Southland Division 1"): "sem fonte",
        ("NRF", "NRF League One"): "sem fonte",
        ("WBP", "WaiBOP League One"): "sem fonte",
        ("CAN", "Canterbury Division 1"): "sem fonte",
        ("NSN", "Nelson Bays Division 3"): "sem fonte",
        ("MBH", "Marlborough Division 2"): "sem fonte",
        ("SCA", "South Canterbury Division 2"): "sem fonte",
        ("OTA", "Otago Division 2"): "sem fonte",
        ("STL", "Southland Division 2"): "sem fonte",
        ("NTL", "NRF Northland Division 1"): "sem fonte",
        ("AUK", "NRF Division 1"): "sem fonte",
        ("WKO", "Waikato Division 1"): "sem fonte",
        ("BOP", "Bay League Division 1"): "sem fonte",
        ("MWT", "Horizons Championship"): "sem fonte",
        ("HKB", "Hawke's Bay Championship"): "sem fonte",
        ("GIS", "Tairāwhiti Championship"): "sem fonte",
        ("TKI", "Taranaki Championship"): "sem fonte",
        ("CAP", "Capital 2"): "sem fonte",
        ("CAN", "Canterbury Division 2"): "sem fonte",
        ("NSN", "Nelson Bays Division 4"): "sem fonte",
        ("SCA", "South Canterbury Division 3"): "sem fonte",
        ("OTA", "Otago Division 3"): "sem fonte",
        ("OTA", "North Otago Championship"): "sem fonte",
    },
    "NCL": {
        ("NOU", "Ligue de Nouméa"): "sem fonte",
        ("", "Ligues régionales de la Grande Terre"): "conjunto",
        ("", "Championnats de district de la Grande Terre"): "conjunto",
        ("", "Coupe Gillespie"): "sem fonte",
    },
    "TAH": {
        ("", "Coupe des Îles"): "sem fonte",
    },
    "FIJ": {
        ("", "Ricarnie Cup"): "sem fonte",
    },
    "PNG": {
        ("", "Highlands Regional Championship"): "sem fonte",
        ("NCD", "Port Moresby Soccer Association Premier Division"): "sem fonte",
        ("LAE", "Lae Soccer Association League"): "sem fonte",
        ("LAE", "Lahi Regional League"): "sem fonte",
        ("GKA", "Goroka Soccer Association League"): "sem fonte",
        ("HGU", "Mount Hagen Soccer Association League"): "sem fonte",
        ("WAU", "Wau Kik"): "sem fonte",
        ("WBG", "Wabag Soccer Association League"): "sem fonte",
        ("KIM", "Kimbe Soccer Association League"): "sem fonte",
        ("MAG", "Madang Soccer Association League"): "sem fonte",
        ("MRL", "Manus Soccer League"): "sem fonte",
        ("EBR", "East New Britain Soccer League"): "sem fonte",
        ("NSB", "Bougainville League"): "sem fonte",
        ("", "National District Championship"): "sem fonte",
    },
}

# D-276: o MUNDO por importância
ORDEM_MUNDO = [
    "Copa Mundial de Clubes de la FIFA",
    "Copa Intercontinental",
    "Copa Intercontinental de la FIFA",
    "Copa Rio",
    "Copa Interamericana",
    "Afro-Asian Club Championship",
    "Copa Suruga Bank",
    "Supercopa de Campeones Intercontinentales",
    "Torneio Octogonal Rivadávia Corrêa Meyer",
    "Copa Iberoamericana",
    "Arab Club Champions Cup",
    "Arab Cup Winners' Cup",
    "Arab Super Cup",
    "Coupe des clubs champions de l'Outre-Mer",
    "Copa Pre-Libertadores",
]

# INVR-018: a fase nacional do Nepal espera o Guilherme dizer se é parte do nep-1
MARCAS.setdefault("NEP", {})[("", "ANFA National League")] = "aguarda decisão"

# 2ª reconferência do inventário (30/12/2026): partes novas e trocadas (D-301, D-303, RC5-525, RC5-526, RC5-529 a RC5-531)
REVISAO2_PARTES = {
    "BOL": [
    ("L", "Primera A de la Asociación de Fútbol de La Paz (1950-1957)", "División Profesional del Fútbol Boliviano",
     "Torneo Profesional da AFLP de 1950 a 1953 e Torneo Integrado de 1954 a 1957, o campeonato boliviano da época. No "
     "pacote bol-1, já são as edições (Campeonato de La Paz 1950 a 1953, Torneo Integrado 1954 a 1957). Os anos de 1914 a "
     "1949 e de 1958 em diante são linhas próprias.", True, ""),
    ],
    "DEN": [
    ("", "Provinsmesterskabsturneringen", "Landsfodboldturneringen",
     "Fase provincial do campeonato dinamarquês de 1913 a 1927: o vencedor ia à final contra o campeão de Copenhague."
     " Já no pacote den-1 (fase Torneio provincial). As edições de 1928 a 1931, torneio à parte e sem vaga, ficam na"
     " linha Provinsmesterskabsturneringen (1928-1931).", True),
    ],
    "COL": [
    ("", "Torneo Nacional de Reservas (2002)", "Categoría Primera B",
     "A edição de 2002, jogada junto com a Primera B. No pacote col-2, já estão os jogos; as outras edições ficam na "
     "linha Torneo Nacional de Reservas.", True),
    ],
    "VEN": [
    ("", "Segunda División amateur de Venezuela", "Segunda División de Venezuela",
     "2º nível da era amadora em 1939 (clubes de Caracas, com acesso à Primera). O pacote ven-2 tem a de 1944 e não a"
     " de 1939: ajuste do ven-2, não competição nova.", False),
    ("", "Torneo Aspirantes de Venezuela", "Tercera División de Venezuela",
     "Torneio amador de acesso, 3º nível de 1990/91 a 1995/96. O pacote ven-3 tem de 1999/00 a 2005/06 (linha "
     "Torneo Aspirantes de Venezuela (1999-2005)) e não estes anos: ajuste do ven-3, não competição nova.", False),
    ],
    "PER": [
    ("", "División Intermedia", "Liga 2",
     "2º nível em 1986 e 1987, com a Segunda División (a RSSSF dá dois campeões da Segunda nesses anos). O pacote "
     "per-2 tem 1986 e 1987 sem a Intermedia: ajuste do per-2, não competição nova.", False),
    ("LMA", "Liga Mayor de Fútbol de Lima (1976-1982)", "Liga 2",
     "2ª divisão de fato de 1976 a 1982, quando não havia Segunda División (1983-1986 na linha própria). O pacote "
     "per-2 (2º nível de cada época) não tem esses anos: ajuste do per-2, não competição nova, decidido em "
     "30/12/2026 (D-303).", False, ""),
    ],
    "CHI": [
    ("", "Torneo de Apertura de la Primera B de Chile", "Primera B de Chile",
     "Turno ou título interno (Primera B de Chile, 2008-2014). No pacote chi-2, já está como fase (Apertura e "
     "Clausura de 2008 e 2009, Apertura de 2011).", True),
    ("", "Torneo de Clausura de la Primera B de Chile", "Primera B de Chile",
     "Turno ou título interno (Primera B de Chile, 2008-2014). No pacote chi-2, já está como fase (Apertura e "
     "Clausura de 2008 e 2009).", True),
    ],
    "ECU": [
    ("", "Primera Etapa", "Serie A",
     "Turno ou título interno (Serie A); não é campeonato à parte. No pacote ecu-1, já está na fase 'Primeira fase' "
     "(as duas etapas).", True),
    ("", "Segunda Etapa", "Serie A",
     "Turno ou título interno (Serie A); não é campeonato à parte. No pacote ecu-1, já está na fase 'Primeira fase' "
     "(as duas etapas).", True),
    ],
    "NCL": [
    ("ILE", "Championnat des Îles", "Super Ligue",
     "Fase classificatória das ilhas para o título de 2001 a 2011 (fase nacional até 2001, playoff com o campeão "
     "da Grande Terre de 2002 a 2011), como a Division d'Honneur de Grande Terre. O pacote ncl-1 não tem esses "
     "jogos: fora, decidido em 30/12/2026 (D-305), como fase classificatória de ilha não coletada (como Bahamas e "
     "Ilhas Virgens Americanas).", False, ""),
    ],
}
for _pais, _novas in REVISAO2_PARTES.items():
    _atuais = PARTES.setdefault(_pais, [])
    for _nova in _novas:
        _atuais[:] = [_p for _p in _atuais if (_p[0], _p[1]) != (_nova[0], _nova[1])] + [_nova]
for _t in ("Torneo de Apertura de la Primera B de Chile", "Torneo de Clausura de la Primera B de Chile"):
    PAI_DO_TURNO["CHI"].pop(("", _t), None)

# RC5-553: a Top 4 do Lesoto é dos 4 primeiros da liga, não copa aberta: o país fica sem copa na camada 4
COPA_PRINCIPAL.pop("LES", None)
# D-300: as copas sub-regionais da própria CONCACAF são continentais oficiais (camada 1 ativas, 2 extintas)
for _n in ("Copa Centroamericana de Concacaf", "CONCACAF Caribbean Cup", "Caribbean Club Shield"):
    INTERNACIONAL["CONCACAF"][_n] = "continental"
# D-302: a ANFA National League é competição própria, sem a marca
MARCAS["NEP"].pop(("", "ANFA National League"), None)
MARCAS["PER"].pop(("LMA", "Liga Mayor de Fútbol de Lima"), None)

# D-297: o MUNDO em passos: 1 (camada 1) os mundiais; 3 (camada 2) as outras intercontinentais oficiais; 4 (camada 6) as menores.
# A ordem dentro de cada passo é a de ORDEM_MUNDO.
ORDEM_MUNDO = [
    "Copa Mundial de Clubes de la FIFA", "Copa Intercontinental", "Copa Intercontinental de la FIFA",
    "Copa Rio", "Torneio Octogonal Rivadávia Corrêa Meyer", "Copa Interamericana", "Afro-Asian Club Championship",
    "Copa Suruga Bank", "Supercopa de Campeones Intercontinentales", "Copa Iberoamericana", "UEFA–CONMEBOL Club Challenge",
    "Arab Club Champions Cup", "Arab Cup Winners' Cup", "Arab Super Cup", "Coupe des clubs champions de l'Outre-Mer",
    "Copa Pre-Libertadores", "Copa Gran Almirante Pedro Luis Brion",
]
PASSO_MUNDO = {**{n: 1 for n in ORDEM_MUNDO[:3]}, **{n: 2 for n in ORDEM_MUNDO[3:11]}, **{n: 6 for n in ORDEM_MUNDO[11:]}}

# D-298: a copa principal de cada época (antecessora sem unificação da copa da camada 4), na camada logo depois da 7
COPA_EPOCA = {
    "ZAM": [("", "Independence Cup")], "SWZ": [("", "Swazi Cup")], "BEN": [("", "Coupe de l'Indépendance")],
    "TAN": [("", "Nyerere Cup")], "MWI": [("", "Kamuzu Cup")], "BDI": [("", "Coupe du Burundi")],
    "KSA": [("", "Crown Prince Cup")],
    "SGP": [("", "Singapore Amateur Football Association Challenge Cup"), ("", "FAS President's Cup")],
    "MLT": [("", "Cousis Shield")], "MEX": [("", "Copa Tower"), ("", "Copa Eliminatoria")],
}

# camada dada à mão (pais -> (uf, nome) -> camada); D-302: a ANFA National League com os outros torneios nacionais ativos
CAMADA_A_MAO = {"NEP": {("", "ANFA National League"): 10}}

# RC5-560 (3º recado da revisão, 30/12/2026): mais copas principais de outra época, as que a observação dá como antecessora
# (ou sucessora) sem unificação da copa da camada 4. As copas das repúblicas soviéticas ficam na camada 13: os clubes de cima
# jogavam a Copa da URSS. A SASF Cup (federação paralela da África do Sul) também fica na 13.
for _pais, _uf_nome in [
    ("BER", "B.A.A. Cup"), ("BER", "Medal Competition"), ("BER", "B.F.A. Cup"),
    ("MAR", "Coupe du Maroc"), ("MAR", "Coupe du Sultan"), ("ALG", "Coupe d'Algérie (1957-1962)"),
    ("COD", "Coupe de l'ARSC"), ("MLI", "Coupe du Soudan Français"), ("GUI", "Coupe Vadier"),
    ("NIG", "Coupe du Gouvernement du Niger"), ("GNB", "Taça da Guiné"), ("HAI", "Coupe Borno"),
    ("SLV", "Torneo de Copa de El Salvador"), ("SLV", "Copa El Salvador"), ("ARU", "Koningin Wilhelmina Wisselbeker"),
    ("ARU", "Koningin Juliana Beker"), ("PAR", "Torneo República"),
    ("DEN", "Danmarkspokalturneringen"), ("SUI", "Och-Cup"), ("POR", "Campeonato de Portugal (1922-1938)"),
    ("AUS", "Australia Cup (1962-1968)"), ("AUS", "NSL Cup"), ("JAM", "All-Island Knockout Championship"),
    ("UGA", "UFA Cup"), ("PHI", "PFF National Men's Club Championship"),
]:
    COPA_EPOCA.setdefault(_pais, []).append(("", _uf_nome))

# RC5-565 (4º recado da revisão, 30/12/2026): mais copas principais de outra época pelo mesmo critério. A Copa República
# do Paraguai de 1964-1966 saiu (RC5-569): era um jogo entre dois campeões, não a copa principal. A President's Cup coreana,
# paralela ao campeonato nacional, fica na 13. As copas das repúblicas soviéticas e iugoslavas também.
for _pais, _nome in [
    ("CHI", "Campeonato de Apertura de Chile"), ("CHN", "Chinese FA Cup (1956-1992)"),
    ("KOR", "All Joseon Football Championship"), ("KOR", "Korean National Football Championship"),
    ("TPE", "CTFA Cup"), ("TPE", "Chung Cheng Cup"), ("VGB", "Terry Evans Knockout Cup"),
    ("CUW", "Koningin Wilhelmina Wisselbeker"), ("CUW", "Koningin Juliana Wisselbeker"), ("NAM", "Mainstay Cup"),
    ("ZIM", "Austen Cup"), ("CMR", "Coupe du Cameroun (1941-1959)"), ("CAN", "Challenge Trophy"),
    ("ESP", "Copa de la Coronación"), ("AUT", "Niederösterreichischer Cup (1915-1918)"), ("FRA", "Coupe de France du CFI"),
    ("KEN", "Girouard Cup"), ("MTQ", "Coupe Théolade"), ("NCA", "Copa de Nicaragua"), ("TCA", "TCIFA FA Cup"),
    ("NCL", "Coupe Gillespie"),
]:
    COPA_EPOCA.setdefault(_pais, []).append(("", _nome))
