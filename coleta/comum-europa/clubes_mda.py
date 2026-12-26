"""Cadastro dos clubes moldavos (mda-1).

Chave: o nome de exibição no painel, o nome do artigo da Wikipédia sem a sigla (FC, CS, CSF, CF) e sem o ano dos
refundados ("Zimbru Chișinău", "Sheriff Tiraspol", "Tiligul-Tiras Tiraspol", artigo CS Tiligul-Tiras Tiraspol; "Spartanii
Sportul", artigo CSF Spartanii Sportul). Ficam com a sigla os clubes cujo nome é o da cidade (FC Bălți, FC Tiraspol, FC
Tighina, FC Ungheni, FC Florești, FC Costuleni), como o OFK Beograd do srb-1. O Rapid Ghidighici de 2005 a 2008 (artigo
"FC Rapid Ghidighici (2005–2008)", o "Rapid" que desistiu em 2007/08, com os jogos anulados) fica com os anos, para não se
confundir com o FC Rapid Ghidighici (o clube do exército de 1950: SKA/Victoria Cahul, Steaua, CSCA-Steaua e CSCA-Rapid
Chișinău, Rapid Ghidighici), que é outro artigo. País: MDA para todos, também os da Transnístria (Sheriff, Tiligul-Tiras,
FC Tiraspol, Dinamo-Auto, Iskra-Stal, FC Tighina, Happy End, Energhetic), como o escopo aprovado em 23/12/2026, com a
observação (OBSERVACAO).

Identidade (Guilherme, 23/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 23/12/2026): o Constructorul Chișinău (campeão de 1996/97) com o FC Tiraspol ("FC
Constructorul Chișinău" vai para FC Tiraspol: o clube mudou-se para Tiraspol em 2001/02); o Olimpia, o Zaria e o CSF Bălți
com o FC Bălți; o Dinamo Bender com o FC Tighina; o CSCA-Rapid Chișinău com o FC Rapid Ghidighici; o Amocom e o Sportul
Chișinău com o Unisport-Auto; o Cristalul Fălești com o Spicul Fălești; o FC Prut
(1992) com o Prut Leova; o Viitorul Orhei com o Milsami; o FC Hîncești (2001/02 e 2002/03) com o Petrocub Hîncești; o
Agro Chișinău com o Agro-Goliador; o FC Politehnica Chișinău com o Politehnica UTM; o CF Gagauziya (2010/11) com o Univer
Comrat; o FC Saxan com o FC Saksan; o Dacia Chișinău e o Dacia Buiucani são artigos diferentes.

Revisão de 26/12/2026: o Steaua Chișinău de 2004/05 vai para o FC Rapid Ghidighici, o clube de 1950 (D-242, MDA1-002: a
Wikipédia ru, "Рапид (Гидигич, 1950)", tem "2003—2005 — «Стяуа» (Кишинёв)", e o Rapid de 2005 só foi fundado em 2005; o
redirecionamento da en "Steaua Chișinău" -> "FC Rapid Ghidighici (2005–2008)" é que está errado). O Codru Călărași (1992/93
a 1996/97), que a en redireciona para o ULIM Chișinău, nome que o clube nunca usou na liga, fica no cadastro com o nome e a
cidade da época (MDA1-003; avisos-do-painel.md, seção 4).

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve "Zimbrul",
"Constructorul Chis.", "Dinamo Codru Chis.", "Tricon Cahul", "Bugiac", "Victoria", "Haiduc-Sporting", "Serif", "CSCA-Rapid", "Sf. Gheorghe").
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "Academia Chișinău": ["Chișinău", "MDA"], "Agro-Goliador Chișinău": ["Chișinău", "MDA"],
    "Attila Ungheni": ["Ungheni", "MDA"], "Bugeac Comrat": ["Comrat", "MDA"], "Cahul-2005": ["Cahul", "MDA"],
    "Ciuhur Ocnița": ["Ocnița", "MDA"], "Codru Lozova": ["Lozova", "MDA"], "Dacia Buiucani": ["Chișinău", "MDA"],
    "Dacia Chișinău": ["Chișinău", "MDA"], "Dinamo-Auto Tiraspol": ["Tiraspol", "MDA"],
    "Energhetic Dubăsari": ["Dubăsari", "MDA"], "FC Bălți": ["Bălți", "MDA"], "FC Costuleni": ["Costuleni", "MDA"],
    "FC Florești": ["Florești", "MDA"], "FC Tighina": ["Bender", "MDA"], "FC Tiraspol": ["Tiraspol", "MDA"],
    "FC Ungheni": ["Ungheni", "MDA"], "Happy End Camenca": ["Camenca", "MDA"], "Iskra-Stal": ["Rîbnița", "MDA"],
    "Locomotiva Basarabeasca": ["Basarabeasca", "MDA"], "MHM-93 Chișinău": ["Chișinău", "MDA"],
    "Milsami Orhei": ["Orhei", "MDA"], "Moldova Boroseni": ["Boroșenii Noi", "MDA"],
    "Moldova-Gaz Chișinău": ["Chișinău", "MDA"], "Nistru Cioburciu": ["Cioburciu", "MDA"],
    "Nistru Otaci": ["Otaci", "MDA"], "Petrocub Hîncești": ["Hîncești", "MDA"],
    "Politehnica UTM Chișinău": ["Chișinău", "MDA"], "Progresul Briceni": ["Briceni", "MDA"],
    "Prut Leova": ["Leova", "MDA"], "Rapid Ghidighici": ["Ghidighici", "MDA"],
    "Rapid Ghidighici (2005–2008)": ["Chișinău", "MDA"], "Roma Bălți": ["Bălți", "MDA"],
    "Saksan": ["Ceadîr-Lunga", "MDA"], "Sfîntul Gheorghe": ["Suruceni", "MDA"], "Sheriff Tiraspol": ["Tiraspol", "MDA"],
    "Sinteza Căușeni": ["Căușeni", "MDA"], "Spartanii Sportul": ["Selemet", "MDA"],
    "Speranța Crihana Veche": ["Crihana Veche", "MDA"], "Speranța Nisporeni": ["Nisporeni", "MDA"],
    "Spicul Chișcăreni": ["Chișcăreni", "MDA"], "Spicul Fălești": ["Fălești", "MDA"],
    "Spumante Cricova": ["Cricova", "MDA"], "Stimold-MIF Chișinău": ["Chișinău", "MDA"],
    "Tiligul-Tiras Tiraspol": ["Tiraspol", "MDA"], "Torentul Chișinău": ["Chișinău", "MDA"],
    "Codru Călărași": ["Călărași", "MDA"], "Unisport-Auto Chișinău": ["Chișinău", "MDA"],
    "Univer Comrat": ["Comrat", "MDA"], "Universul Ciuciuleni": ["Ciuciuleni", "MDA"],
    "Veris Chișinău": ["Chișinău", "MDA"], "Zimbru Chișinău": ["Chișinău", "MDA"],
    # (só em 2026/27, fora do escopo: para saber quem caiu em 2025/26; não vai para o pacote)
    "Real Sireți": ["Sireți", "MDA"],
}

# clubes da Transnístria (país MDA, com a observação: escopo aprovado em 23/12/2026)
_TRANS = ("clube de {c}, na Transnístria (região separatista, de fato fora do controle do governo moldavo); joga a liga "
          "moldava; país MDA, como o escopo aprovado")
OBSERVACAO: dict[str, str] = {
    "Sheriff Tiraspol": _TRANS.format(c="Tiraspol"), "Tiligul-Tiras Tiraspol": _TRANS.format(c="Tiraspol"),
    "FC Tiraspol": ("o Constructorul Chișinău, mudado para Tiraspol (Transnístria) em 2001/02, onde jogou até 2014/15; "
                    "país MDA, como o escopo aprovado"),
    "Dinamo-Auto Tiraspol": _TRANS.format(c="Tiraspol (Ternovca)"), "Iskra-Stal": _TRANS.format(c="Rîbnița"),
    "FC Tighina": _TRANS.format(c="Bender (Tighina)"), "Happy End Camenca": _TRANS.format(c="Camenca"),
    "Energhetic Dubăsari": _TRANS.format(c="Dubăsari"),
    "Rapid Ghidighici": ("o clube do exército de 1950 (Wikipédia ru, \"Рапид (футбольный клуб, Гидигич, 1950)\"): SKA e "
                         "SKA-Victoria em Cahul (até 1998; Victoria Cahul na liga em 1996/97 e 1997/98), Steaua em Chișinău "
                         "(2003-2005; na liga em 2004/05), CSCA-Steaua e CSCA-Rapid em Chișinău (2007-2011), Rapid em "
                         "Ghidighici (2011-2014); o Steaua de 2004/05 aqui pela D-242 (o Rapid Ghidighici de 2005 a 2008 é "
                         "outro clube, fundado em 2005)"),
    "Codru Călărași": ("jogou a liga como Codru Călărași, de 1992/93 a 1996/97; a Wikipédia en redireciona o nome para o "
                       "CS ULIM Chișinău, nome que o clube não usou na liga"),
}

# alvo do link da Wikipédia (como está nas tabelas e nas matrizes das temporadas) -> chave
LINKS = {
    "CF Univer Comrat": "Univer Comrat", "CF Gagauziya": "Univer Comrat",
    "CS Tiligul-Tiras Tiraspol": "Tiligul-Tiras Tiraspol", "FC Tiligul-Tiras Tiraspol": "Tiligul-Tiras Tiraspol",
    "Tiligul Tiraspol": "Tiligul-Tiras Tiraspol", "CSF Spartanii Sportul": "Spartanii Sportul",
    "FC Academia Chișinău": "Academia Chișinău", "FC Agro-Goliador Chișinău": "Agro-Goliador Chișinău",
    "Agro Chișinău": "Agro-Goliador Chișinău", "FC Agro Chișinău": "Agro-Goliador Chișinău",
    "FC Agro-Goliador Chişinău": "Agro-Goliador Chișinău", "FC Attila Ungheni": "Attila Ungheni",
    "Attila Ungheni": "Attila Ungheni", "FC Bugeac Comrat": "Bugeac Comrat", "Bugeac Comrat": "Bugeac Comrat",
    "FC Bălți": "FC Bălți", "CSF Bălți": "FC Bălți", "FC Olimpia": "FC Bălți", "FC Olimpia Bălţi": "FC Bălți",
    "FC Olimpia Bălți": "FC Bălți", "FC Zaria Bălți": "FC Bălți", "Olimpia Bălți": "FC Bălți",
    "FC Cahul-2005": "Cahul-2005", "FC Tricon Cahul": "Cahul-2005", "FC Ciuhur Ocnița": "Ciuhur Ocnița",
    "Ciuhur Ocniţa": "Ciuhur Ocnița", "Ciuhur Ocnița": "Ciuhur Ocnița", "FC Codru Lozova": "Codru Lozova",
    "FC Costuleni": "FC Costuleni", "FC Dacia Buiucani": "Dacia Buiucani", "Dacia Buiucani": "Dacia Buiucani",
    "FC Dacia Chișinău": "Dacia Chișinău", "FC Dinamo-Auto Tiraspol": "Dinamo-Auto Tiraspol",
    "FC Energhetic Dubăsari": "Energhetic Dubăsari", "Energhetic Dubăsari": "Energhetic Dubăsari",
    "FC Florești": "FC Florești", "FC Happy End Camenca": "Happy End Camenca", "FC Iskra-Stal": "Iskra-Stal",
    "FC Iskra-Stal Rîbniţa": "Iskra-Stal", "FC Iskra-Stal Rîbnița": "Iskra-Stal",
    "FC Locomotiva Basarabeasca": "Locomotiva Basarabeasca", "Locomotiva Basarabeasca": "Locomotiva Basarabeasca",
    "Locomotiva Basarabească": "Locomotiva Basarabeasca", "FC MHM-93 Chișinău": "MHM-93 Chișinău",
    "MHM 93 Chişinău": "MHM-93 Chișinău", "MHM 93 Chișinău": "MHM-93 Chișinău", "MHM-93 Chișinău": "MHM-93 Chișinău",
    "FC Milsami Orhei": "Milsami Orhei", "FC Viitorul Orhei": "Milsami Orhei", "FC Moldova Boroseni": "Moldova Boroseni",
    "Moldova Boroseni": "Moldova Boroseni", "Moldova Boroşeni": "Moldova Boroseni",
    "FC Moldova-Gaz Chișinău": "Moldova-Gaz Chișinău", "Moldova Gaz Chişinău": "Moldova-Gaz Chișinău",
    "Moldova Gaz Chișinău": "Moldova-Gaz Chișinău", "Moldova-Gaz Chișinău": "Moldova-Gaz Chișinău",
    "FC Nistru Cioburciu": "Nistru Cioburciu", "Nistru Cioburciu": "Nistru Cioburciu", "FC Nistru Otaci": "Nistru Otaci",
    "FC Petrocub Hîncești": "Petrocub Hîncești", "FC Hîncesti": "Petrocub Hîncești", "FC Hîncești": "Petrocub Hîncești",
    "FC Politehnica UTM Chișinău": "Politehnica UTM Chișinău", "FC Politehnica Chișinău": "Politehnica UTM Chișinău",
    "FC Progresul Briceni": "Progresul Briceni", "Progresul Briceni": "Progresul Briceni", "FC Prut Leova": "Prut Leova",
    "FC Prut": "Prut Leova", "FC Rapid Ghidighici": "Rapid Ghidighici", "CSCA-Rapid Chişinău": "Rapid Ghidighici",
    "CSCA-Rapid Chișinău": "Rapid Ghidighici", "CSCA–Rapid Chişinău": "Rapid Ghidighici",
    "CSCA–Rapid Chișinău": "Rapid Ghidighici", "FC Rapid Ghidighici (2005–2008)": "Rapid Ghidighici (2005–2008)",
    "FC Rapid Ghidighici (2005–08)": "Rapid Ghidighici (2005–2008)",
    # (D-242: o link "Steaua Chișinău" da tabela de 2004/05 redireciona para o Rapid de 2005; o Steaua é o clube de 1950)
    "Steaua Chișinău": "Rapid Ghidighici",
    "FC Saksan": "Saksan", "FC Saxan": "Saksan", "FC Sfîntul Gheorghe": "Sfîntul Gheorghe",
    "FC Sfântul Gheorghe Suruceni": "Sfîntul Gheorghe", "FC Sheriff Tiraspol": "Sheriff Tiraspol",
    "FC Sinteza Căușeni": "Sinteza Căușeni", "Sinteza Căuşeni": "Sinteza Căușeni", "Sinteza Căușeni": "Sinteza Căușeni",
    "FC Speranța Crihana Veche": "Speranța Crihana Veche", "FC Spicul Chișcăreni": "Spicul Chișcăreni",
    "FC Spicul Fălești": "Spicul Fălești", "Cristalul Făleşti": "Spicul Fălești", "Cristalul Fălești": "Spicul Fălești",
    "FC Spumante Cricova": "Spumante Cricova", "Spumante Cricova": "Spumante Cricova", "FC Tighina": "FC Tighina",
    "FC Dinamo Bender": "FC Tighina", "FC Tiraspol": "FC Tiraspol", "Constructorul Chişinău": "FC Tiraspol",
    "Constructorul Chișinău": "FC Tiraspol", "FC Constructorul Chișinău": "FC Tiraspol",
    "FC Torentul Chișinău": "Torentul Chișinău", "Torentul Chişinău": "Torentul Chișinău",
    "Torentul Chișinău": "Torentul Chișinău", "FC Ungheni": "FC Ungheni",
    "FC Unisport-Auto Chișinău": "Unisport-Auto Chișinău", "Amocom Chişinău": "Unisport-Auto Chișinău",
    "Amocom Chișinău": "Unisport-Auto Chișinău", "FC Unisport-Auto Chişinău": "Unisport-Auto Chișinău",
    "Sportul Chişinău": "Unisport-Auto Chișinău", "Sportul Chișinău": "Unisport-Auto Chișinău",
    "FC Universul Ciuciuleni": "Universul Ciuciuleni", "Universul Ciuciuleni": "Universul Ciuciuleni",
    "FC Veris Chișinău": "Veris Chișinău", "FC Veris": "Veris Chișinău", "FC Zimbru Chișinău": "Zimbru Chișinău",
    "FC Zimbru Chişinău": "Zimbru Chișinău", "Zimbru Chișinău": "Zimbru Chișinău", "Roma Bălți": "Roma Bălți",
    "Roma Bălţi": "Roma Bălți", "Speranța Nisporeni": "Speranța Nisporeni", "Speranţa Nisporeni": "Speranța Nisporeni",
    "Stimold-MIF Chișinău": "Stimold-MIF Chișinău", "Stimold MIF Chişinău": "Stimold-MIF Chișinău",
    "Stimold MIF Chișinău": "Stimold-MIF Chișinău", "ULIM Chișinău": "Codru Călărași", "Codru Călăraşi": "Codru Călărași",
    "Codru Călărași": "Codru Călărași",
}

# código do ogol -> chave (preenchido pelos calendários; desde 2007/08)
OGOL: dict[str, str] = {
    "55088": "Dacia Buiucani", "105309": "Codru Lozova", "84785": "Dinamo-Auto Tiraspol", "12475": "FC Bălți",
    "249579": "FC Florești", "30560": "Milsami Orhei", "98005": "Petrocub Hîncești", "30559": "Sfîntul Gheorghe",
    "1085": "Zimbru Chișinău", "12474": "Politehnica UTM Chișinău", "sheriff": "Sheriff Tiraspol",
    "247191": "Spartanii Sportul", "226611": "Speranța Nisporeni", "105523": "Real Sireți",
    "13651": "Academia Chișinău", "12472": "FC Tighina", "45251": "FC Costuleni", "2020": "Dacia Chișinău",
    "1086": "Nistru Otaci", "91163": "Saksan", "2019": "FC Tiraspol", "76471": "Veris Chișinău",
    "12473": "Iskra-Stal", "12471": "Rapid Ghidighici", "75634": "Speranța Crihana Veche",
    "105189": "Spicul Chișcăreni", "2021": "Tiligul-Tiras Tiraspol", "45252": "Univer Comrat",
    "105308": "FC Ungheni",
}

# nome normalizado (o da RSSSF e o do ogol sem código) -> chave
PADROES: list[tuple[str, str]] = [
    (r"^(fc )?(zimbru|zimbrul)( chisinau| chis)?$", "Zimbru Chișinău"),
    (r"^(fc )?(sheriff|serif)( tiraspol)?$", "Sheriff Tiraspol"),
    (r"^(cs |fc )?tiligul( tiras)?( tiraspol)?$", "Tiligul-Tiras Tiraspol"),
    (r"^(fc )?(constructorul|cosntructorul|constuctorul|constructorul 93|constructorul agro)( chisinau| chis| cioburciu)?$|^(fc )?tiraspol$",
     "FC Tiraspol"),
    (r"^(fc |csf )?(olimpia|zaria|balti)( balti)?$|^fc balti$|^csf balti$", "FC Bălți"),
    (r"^(fc )?(tighina|dinamo bender|dinamo tighina)( bender)?$|^dinamo$", "FC Tighina"),
    (r"^(fc )?(bugeac|bugiac)( comrat)?$", "Bugeac Comrat"),
    (r"^(css |fc )?(amocom|sportul( studentesc)?|unisport( auto)?)( chisinau| chis)?$", "Unisport-Auto Chișinău"),
    (r"^(fc )?(dinamo codru|torentul)( chisinau| chis)?$", "Torentul Chișinău"),
    (r"^(csf )?speranta( nisporeni)?$", "Speranța Nisporeni"),
    (r"^(fc )?(cristalul|spicul)( falesti)$|^cristalul$", "Spicul Fălești"),
    (r"^(fc )?moldova( borosenii?( noi)?)?$", "Moldova Boroseni"),
    (r"^(fc )?(constructorul leova|prut)( leova)?$", "Prut Leova"),
    (r"^(fc )?nistru( otaci| o)?$|^nistru (unisport|unusport)( otaci)?$", "Nistru Otaci"),
    (r"^(fc )?nistru( cioburciu| c| ciob)$", "Nistru Cioburciu"),
    (r"^(fc )?(codru|codru ulim|ulim)( calarasi| chisinau)?$", "Codru Călărași"),
    (r"^(fc )?universul( ciuciuleni)?$", "Universul Ciuciuleni"),
    (r"^(fc )?(tricon|cahul|cahul 2005)( cahul)?$", "Cahul-2005"),
    # (o Victoria Cahul de 1996/97 e 1997/98: as temporadas ligam a "CSCA-Rapid Chișinău", que vai para o FC Rapid Ghidighici)
    (r"^(csa |csca )?victoria( cahul)?$", "Rapid Ghidighici"),
    (r"^(fc )?(vilia|progresul)( briceni)?$", "Progresul Briceni"),
    (r"^(fc )?sinteza( causeni)?$", "Sinteza Căușeni"),
    (r"^(fc )?(agro|agro goliador)( chisinau)?$", "Agro-Goliador Chișinău"),
    (r"^(fc )?mhm( 93)?( chisinau)?$", "MHM-93 Chișinău"),
    (r"^(fc )?spumante( cricova)?$", "Spumante Cricova"),
    (r"^(fc )?attila( ungheni)?$", "Attila Ungheni"),
    (r"^(fc )?ciuhur( ocnita)?$", "Ciuhur Ocnița"),
    (r"^(fc )?locomotiva( basarabeasca)?$", "Locomotiva Basarabeasca"),
    (r"^(fc )?stimold( mif)?( chisinau)?$", "Stimold-MIF Chișinău"),
    (r"^(fc )?(sindicat )?moldova gaz( chisinau)?$", "Moldova-Gaz Chișinău"),
    (r"^(fc )?roma( balti)?$", "Roma Bălți"),
    (r"^(fc )?(energhetic|energetic)( dubasari)?$", "Energhetic Dubăsari"),
    (r"^(fc )?happy end( camenca)?$", "Happy End Camenca"),
    # (o Haiduc-Sporting de 2000/01: a temporada liga a "FC Politehnica Chișinău", que vai para o Politehnica UTM)
    (r"^(fc )?(haiduc|haiduc sporting|haiducul)( hincesti)?$", "Politehnica UTM Chișinău"),
    (r"^(fc )?(hincesti|petrocub|petrocub hincesti)( hincesti)?$", "Petrocub Hîncești"),
    (r"^(fc )?(dacia)( chisinau)?$", "Dacia Chișinău"),
    (r"^(fc )?(dacia buiucani|dacia buiuc|dacia bui)( chisinau)?$", "Dacia Buiucani"),
    (r"^(fc )?(politehnica|politechnica|politehnica utm)( chisinau)?$", "Politehnica UTM Chișinău"),
    (r"^(fc )?(steaua|csca steaua)( chisinau)?$", "Rapid Ghidighici"),   # (D-242)
    (r"^(fc )?(csca rapid|rapid|csca)( chisinau| ghidighici)?$", "Rapid Ghidighici"),
    (r"^(fc )?(iskra stal|iskra|iscra stali|iscra stal)( ribnita)?$", "Iskra-Stal"),
    (r"^(fc )?(academia|academica|academia utm)( chisinau)?$", "Academia Chișinău"),
    (r"^(fc )?(viitorul|milsami|milsami ursidos)( orhei)?$", "Milsami Orhei"),
    (r"^(fc |cf )?(gagauziya|univer|univer oguzsport)( comrat)?$", "Univer Comrat"),
    (r"^(fc )?(sf gheorghe|sfgheorghe|sfintul gheorghe|sfantul gheorghe|sf gheorge)( suruceni)?$", "Sfîntul Gheorghe"),
    (r"^(fc )?costuleni$", "FC Costuleni"),
    (r"^(fc )?(speranta crihana|speranta crihana veche)$", "Speranța Crihana Veche"),
    (r"^(fc )?veris( chisinau)?$", "Veris Chișinău"),
    (r"^(fc )?(dinamo auto)( tiraspol)?$", "Dinamo-Auto Tiraspol"),
    (r"^(fc )?(saxan|saksan|saxan gagauziya)( ceadir lunga| caedir lunga)?$", "Saksan"),
    (r"^(fc |cf )?ungheni$", "FC Ungheni"),
    (r"^(fc )?spicul( chiscareni)?$", "Spicul Chișcăreni"),
    (r"^(fc )?codru( lozova)$", "Codru Lozova"),
    (r"^(fc )?floresti$", "FC Florești"),
    (r"^(csf )?(spartanii|spartanii sportul|ssportul|sp sportul|s sportul)( selemet)?$", "Spartanii Sportul"),
]

# (sem refundados que o ogol junte num código)
FAMILIAS: list[list[str]] = []


def por_temporada(c: str | None, t: str | None) -> str | None:
    """O "Codru" das fontes sem link: o Codru Călărași até 2000/01, o Codru Lozova desde 2019; o "Speranța": a de
    Nisporeni, menos em 2012/13 e 2013/14 (a de Crihana Veche)."""
    if c in ("Codru Călărași", "Codru Lozova") and t:
        return "Codru Călărași" if int(t[:4]) < 2010 else "Codru Lozova"
    if c in ("Speranța Nisporeni", "Speranța Crihana Veche") and t:
        return "Speranța Crihana Veche" if t in ("2012/13", "2013/14") else "Speranța Nisporeni"
    return c


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ.]", "", s or "")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


_INDICE = {_normal(k): k for k in CLUBES}
_INDICE.update({_normal(a): c for a, c in LINKS.items() if _normal(a) not in _INDICE})
_PADROES = [(re.compile(p), c) for p, c in PADROES]


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    if not alvo:
        return None
    a = alvo.strip()
    return LINKS.get(a, a if a in CLUBES else None)


def esd(nome: str, temporada: str | None = None) -> str | None:
    n = _normal(nome)
    c = None
    for x in (n, re.sub(r"^(?:fc|cf|cs|csf|css)\s+|\s+(?:fc|cf)$", "", n)):
        c = c or _INDICE.get(x)
        if c is None:
            c = next((y for pp, y in _PADROES if pp.search(x)), None)
    return por_temporada(c if c in CLUBES else None, temporada)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return por_temporada(OGOL.get(str(codigo)), temporada)


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
