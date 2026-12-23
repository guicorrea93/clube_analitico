"""Relações do inventário: o que é parte de outra competição (não é campeonato à parte) e as repetidas.
Importado por juntar_inventario.py."""

# repetidas: (escopo da que sai, nome da que sai) -> (UF, nome da que fica, nota para a observação da que fica)
REPETIDAS = {
    ("regional", "Torneio Quadrangular Prefeito Lineu Prestes"): ("SP", "Torneio Prefeito Lineu Prestes", ""),
    ("regional", "Torneio Roberto Ugolini"): ("SP", "Troféu Roberto Ugolini", ""),
    ("regional", "Torneio Maria Quitéria"): ("BA", "Taça Maria Quitéria", ""),
    ("regional", "Torneio Roquete Reis"): ("DF", "Torneio Roquette Reis", ""),
    ("regional", "Torneio Quadrangular Gilberto Alves"): ("GO", "Torneio Gilberto Alves", ""),
    ("regional", "Torneio Baltasar de Castro"): ("GO", "Torneio Baltazar de Castro", ""),
    ("regional", "Torneio Quadrangular Leonino Caiado"): ("GO", "Copa Leonino Caiado", ""),
    ("regional", "Copa Minas"): ("MG", "Copa Minas", "a edição de 1967 com MG RJ e SP"),
    ("regional", "Torneio Quadrangular de Belo Horizonte"): ("MG", "Copa Minas", "a RSSSF lista as mesmas edições como Torneio Quadrangular de Belo Horizonte (1948-1967)"),
}

# (UF ou "" para nacional/regional, filho, pai, o que representa, já está no site dentro do pai)
PARTES = [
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
]

# turnos cujo pai não é a 1ª divisão do estado
PAI_DO_TURNO = {("RJ", "Taça Santos Dumont"): "Campeonato Carioca - Série A2", ("RJ", "Taça Corcovado"): "Campeonato Carioca - Série A2",
                ("AM", "Taça FAF"): "Campeonato Amazonense - Série B"}
