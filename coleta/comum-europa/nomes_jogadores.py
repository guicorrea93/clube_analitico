"""Nomes de jogadores da ESPN em formato de documento (sobrenomes na frente) -> nome de jogo. Aplicado ao gravar o pacote
(pacote.py), em todas as ligas europeias (revisão RC-004; antes só no Espanhol, ES-006).

Os casos mais frequentes estão aqui, mais os da varredura de 24/11/2026 (o mesmo jogador com o nome de documento e o
nome de jogo no mesmo clube e temporada). Os outros nomes de 3 palavras ou mais (cerca de 2 mil, quase todos nomes de
verdade, como "Kevin De Bruyne") não têm referência para conferir um a um: a ESPN não dá o código do jogador.

unificar() (revisão RC4-015): no mesmo clube, os nomes que só diferem por acento, hífen ou maiúscula (fontes diferentes)
ficam com uma grafia só, a de mais letras acentuadas; DOIS_JOGADORES guarda as exceções (Pepe e Pepê no Porto).
"""
from __future__ import annotations

import html
import re
import unicodedata
from collections import Counter, defaultdict


# nome de jogador da ESPN em formato de documento (sobrenomes na frente) -> nome de jogo. Aplicado ao gravar o pacote
# (pacote.py), em todas as ligas (revisão RC-004; antes só no Espanhol, ES-006)
NOMES_JOGADORES = {
    # varredura de 24/11/2026: o mesmo jogador com o nome de documento e o nome de jogo no mesmo clube e temporada (ESPN)
    "Ricardo Emido Ramalho da Silva": "Ricardo Silva", "Barbosa Rodrigo Tabata": "Rodrigo Tabata",
    "Cesario Marcus Vinicius": "Marcus Vinícius", "Jose Miguel Organista de Simoes Aguiar": "José Aguiar",
    "Vinicius Tulio De Melo": "Túlio de Melo", "Vinicius De Melo": "Túlio de Melo",
    "De Souza Santos Luiz Henrique": "Luiz Henrique", "Souza Santos Luiz Henrique": "Luiz Henrique",
    "Enrique Gabriel Gomez": "Gabriel Gómez", "José Alberto Schaffer": "José Schaffer", "Augustin Gilles Binya": "Gilles Binya",
    "Alexander Fabio Coentrao": "Fábio Coentrão", "Luiz Santos Viana Andre Bahia": "André Bahia",
    "Ricardo Ribeiro Jesus Paulo Machado": "Paulo Machado", "Miguel Costa Nuno Silva": "Nuno Silva",
    "Pedro Jorge Marques Pereira": "Pedro Pereira", "Filipe Tavares Bruno Pinheiro": "Bruno Pinheiro",
    "Alexandre Mauro Almeida": "Mauro Almeida", "Cristian Chagos Tarouco Titi": "Titi",
    "Mohammed Abdel Kader Toure": "Kader Touré", "Jorge Ciro Perdomo Fucile": "Jorge Fucile",
    "Volkan Kursat Bekiroglu": "Volkan Bekiroğlu", "Dos Santos Anderson": "Anderson", "Fabio Da Silva Bilica": "Fábio Bilica",
    "Rodriguez Javi Venta": "Javi Venta", "Gomez Javi Gonzalez": "Javi González", "Jean Pierre Barrientos": "Jean Barrientos",
    "Ernest Webnje Nfor": "Ernest Nfor", "Rosa Ferreira Mombra Bruno Mezenga": "Bruno Mezenga",
    "Kahveci Nihat": "Nihat Kahveci", "Fernando Sanchez Morientes": "Fernando Morientes", "Ismael Aranda Urzaiz": "Ismael Urzaiz",
    "Mendez Ruben Navarro": "Rubén Navarro", "Mocelin Magno": "Magno Mocelin", "Alsocer Raul Molina": "Raúl Molina",
    "Bortolini Pimentel Savio": "Sávio", "Fernandez Manuel Gutierrez Victor": "Víctor Fernández", "Víctor -": "Víctor Fernández",
    "Ballesta Salva": "Salva Ballesta", "Salvador Ballesta Vialcho": "Salva Ballesta",
    "Goncalves da Silva Ailton": "Aílton", "Silva do Nascimento Andre Luiz": "André Luiz", "Jeronimo Baretto Cacau": "Cacau",
    "Eugen Anghel Ewerthon": "Ewerthon", "Duran Fernando Sanz": "Fernando Sanz", "Sanchez Alex Fernandez": "Álex Fernández",
    "Rodrigues Dos Santos Cristiano": "Cristiano", "Francisco Munoz Xisco": "Xisco",
    # Alemão (revisão DE-009: revisao/DE/nomes_espn.txt)
    'Marcelo Marcelinho': 'Marcelinho',
    'Francoaldo Franca': 'França',
    'Cassio Lincoln': 'Lincoln',
    'Cassio Souza Soares Lincoln': 'Lincoln',
    'Bergantin Vinicius': 'Vinícius',
    'Vinicius': 'Vinícius',
    'Hennig Christian Maicon Chris': 'Chris',
    'Christian Maicon Hening Chris': 'Chris',
    'Mazzoli Athirson': 'Athirson',
    'Jiri Stajner': 'Jiří Štajner',
    'Jirí Stajner': 'Jiří Štajner',
    'Antonio Salvo': 'Antonio Di Salvo',
    'Marcelo Jose Bordon': 'Marcelo Bordon',
    'Marcio Santo Borges': 'Márcio Borges',
    'Marcio Borges': 'Márcio Borges',
    'Javier Horacio Pinola': 'Javier Pinola',
    'Ahmed Reda Madouni': 'Ahmed Madouni',
    'Tskitishvili': 'Levan Tskitishvili',
    'Alexander Hleb': 'Aleksandr Hleb',
    'Radoslaw Kaluzny': 'Radosław Kałużny',
    'Radoslav Kaluzny': 'Radosław Kałużny',
    'Vragel Da Silva': 'Vragel da Silva',
    'Niko Kovac': 'Niko Kovač',
    'Nico Kovac': 'Niko Kovač',
    'Dick Van Burik': 'Dick van Burik',
    'Christian Worns': 'Christian Wörns',
    'Rudiger Kauf': 'Rüdiger Kauf',
    'Tomas Zdebel': 'Tomasz Zdebel',
    'David Jarolim': 'David Jarolím',
    'Robert Vittek': 'Róbert Vittek',
    'Christoph Babatz': 'Christof Babatz',
    'Mathieu Delpierre': 'Matthieu Delpierre',
    'Yildiray Basturk': 'Yıldıray Baştürk',
    'Yildiray Bastürk': 'Yıldıray Baştürk',
    'Matthias Abel': 'Mathias Abel',
    'Marc-Andre Kruska': 'Marc-André Kruska',
    'Benjamin Kohler': 'Benjamin Köhler',
    'Marcus Weissenberger': 'Markus Weissenberger',
    'Stefan Kiessling': 'Stefan Kießling',
    'Stefan Kießling (artilheiro 2012': 'Stefan Kießling',
    '13)': 'Stefan Kießling',
    # DE-009: o Léandro do Dortmund (2001-2004), irmão do Dedê (Wikipédia alemã "Leandro de Deus Santos"); o "Camara Do
    # Amaralo Leandro" de 15/03/2003 fica como está (não deu para conferir se é o mesmo)
    'De Deus Santos Leandro': 'Leandro',
    # RC4-015: grafias erradas de uma fonte (a regra de acentos abaixo escolheria a errada)
    'Frëdëric Da Rocha': 'Frédéric Da Rocha', 'Gõrts': 'Görts', 'WIndhausen': 'Windhausen',
    'Marco Van Hoogdalem': 'Marco van Hoogdalem',
    # RC5-045 (por-1): nome de documento da ESPN -> o nome de jogo que o mesmo clube já tem no pacote (ogol, RSSSF); os 4
    # sem par no clube (Dady, Weldon, Mossoró, Marcelão) pela revisão e pela Wikipédia pt
    'Da Silva Muniz Liedson': 'Liédson', 'Salazar Alves Jose Pedro': 'José Pedro', 'Hugo Miguel Ferreira Viana': 'Hugo Viana',
    'Yanick dos Santos Abreu Djalo': 'Yannick Djaló', 'Wenderson Arruda Said Wender': 'Wender', 'Nobre de Jesus Edson': 'Edson',
    'Claudio Zelito da Fonseca Aguiar Lito': 'Lito', 'Jorge Manuel Rebelo Fernandes Silas': 'Silas',
    'Ivanildo Da Silva Marcinho': 'Marcinho', 'Rodrigues Dos Santos Saulo': 'Saúlo', 'da Silva Alves Elias': 'Elias',
    'Joao Paulo Silva Freitas Fajardo': 'Fajardo', 'Pedro Manuel Torres Mantorras': 'Mantorras', 'Pedro Mantorras': 'Mantorras',
    'Elias de Oliveira Rosa Kanu': 'Kanu', 'Alexandre Vilela Bruno Gama': 'Bruno Gama',
    'Fernandes da Silva Jose Manuel': 'Zé Manuel', 'Serra de Oliveira Olberdam': 'Olberdam',
    'Stukas Guedes Luiz Carlos': 'Luiz Carlos', 'Moreira Nunes Renato Queiros': 'Renato Queirós',
    'Sousa Barros Bruno Amaro': 'Bruno Amaro', 'Vieira Jardim Ze Vitor': 'Zé Vitor', 'Bruno Conceicao Carvalho Santos Cris': 'Cris',
    'Miguel Magalhaes de Sousa Flavio Meireles': 'Flávio Meireles', 'Paulo Silva Cesar Peixoto': 'César Peixoto',
    'Alves Washington Regufe Geraldo': 'Geraldo', 'Jorge Leal Rodrigues Helder Barbosa': 'Hélder Barbosa',
    'Junior Afonso Santos Paulao': 'Paulão', 'Carlos Miguel Mondim Saleiro': 'Carlos Saleiro',
    'Soares Gomes Paulo Jorge': 'Paulo Jorge', 'Eduardo Fernando Pereira Dady': 'Dady', 'Santos de Andrade Weldon': 'Weldon',
    'Weldon Santos de Andrade': 'Weldon', 'Marcio Jose da Costa Mossoro': 'Mossoró', 'Anderson Da Silva Marcelao': 'Marcelão',
    'Dorvalino Alves Maciel Lino': 'Lino', 'Junio Cesar Arcanjo Juninho': 'Juninho', 'Luis Pereira de Sousa Jorginho': 'Jorginho',
    'da Silva Santos Ze Carlos': 'Zé Carlos', 'Alberto Medeiros Ricardo Chaves': 'Ricardo Chaves',
    'Vanderson Valter Almeida Vandinho': 'Vandinho', 'Lopes Almeida Nuno Assis': 'Nuno Assis',
    'Manuel Borges Vitor Moreno': 'Vitor Moreno', 'Ferreira De Matos Alonso': 'Alonso',
    'Fernando Moreira Ferreira Abel': 'Abel Ferreira', 'Vanderlei Fernandes Da Silva Derlei': 'Derlei', 'Derlei Derlei': 'Derlei',
    'Laranjeira Miguel Mendes Sandro': 'Sandro', 'Fernandes Angelo Luis Filipe': 'Luis Filipe',
    'Henrique Pataco Joao Tomas': 'João Tomás', 'Luis Miguel Assuncao Joaquim Alhandra': 'Alhandra',
    'Nuno Filipe Rodrigues Laranjeiro': 'Laranjeiro', 'Da Silva Nery Harison': 'Harison',
    'Guterres Silveira Eder Gaucho': 'Éder Gaúcho', 'Ricardo Marques Pereira Monteiro Pedrinha': 'Pedrinha',
    'Bruno Alexandre dos Santos Patacas': 'Patacas', 'Tomas Rui Correia Marinho': 'Marinho',
    'Tiago Carlos Morais Valente': 'Tiago Valente', 'Carlos Morais Tiago Valente': 'Tiago Valente',
    'Silva de Mello Fellype Gabriel': 'Fellype Gabriel', 'Miguel Brandao Carlos Fernandes': 'Carlos Fernandes',
    'Leal Nogueira Mario Sergio': 'Mário Sérgio', 'Alves Moreira Candido Costa': 'Cândido Costa',
    'Jose Vaz Helder Cabral': 'Hélder Cabral', 'Francisco Miguel Soares Chico Silva': 'Chico Silva',
    'de Lemos Faria Marco Paulo': 'Marco Paulo',
    # RC5-044: grafias que sobram depois de consertar os caracteres do cp1252 (o "(" da RSSSF do por-1)
    '(Meyong': 'Meyong',
    # a grafia da Wikipédia; a ESPN dá "Son Heung-Min", e a regra RC4-015 a levava para o artilheiro (24/12/2026)
    'Son Heung-Min': 'Son Heung-min',
}

# RC5-044: caracteres de controle do cp1252 lidos como latin-1 nas fichas do ogol e na RSSSF ("Salihamidić",
# "ONeill"): voltam à letra certa; os apóstrofos tipográficos viram o simples
_CP1252 = {chr(b): bytes([b]).decode("cp1252", errors="replace") for b in range(0x80, 0xA0)}
_APOSTROFOS = str.maketrans({"’": "'", "´": "'", "`": "'", "‘": "'"})


def _consertar(nome: str) -> str:
    if "&" in nome:   # entidades HTML da ESPN ("&#304;Brahim"): a letra que vem depois é resto da caixa alta (RC5-131)
        nome = html.unescape(re.sub(r"(&#?\w+;)([A-Z])(?=[a-z])", lambda m: m.group(1) + m.group(2).lower(), nome))
    if re.search(r"[ÂÃ][\x80-\xbf]", nome):   # UTF-8 lido como latin-1 ("SuÃ¡rez" -> "Suárez"; RC5-131)
        try:
            nome = nome.encode("latin-1").decode("utf-8")
        except (UnicodeEncodeError, UnicodeDecodeError):
            pass
    s = "".join(_CP1252.get(c, c) for c in nome).translate(_APOSTROFOS)
    return re.sub(r"\s+", " ", s).strip()

# RC4-015: no mesmo clube, nomes iguais a menos de acento, hífen ou maiúscula são o mesmo jogador em fontes diferentes
# (ESPN sem acento, ogol e RSSSF com): fica a grafia com mais letras acentuadas e, no empate, a mais usada. Exceções:
# dois jogadores diferentes com o nome quase igual no mesmo clube (clube, nome sem acento)
DOIS_JOGADORES = {("Porto", "pepe"), ("Hamburgo", "scholl")}   # Pepe e Pepê; Schöll (1968) e Scholl (1994)


def nome_jogador(nome: str | None) -> str | None:
    if not nome:
        return nome
    nome = _consertar(nome)
    return NOMES_JOGADORES.get(nome, nome)


def _sem_acento(nome: str) -> str:
    """Chave do jogador no clube: sem acento, hífen, ponto, apóstrofo e espaço ("G.Müller" = "G. Müller", "K-H.Förster" =
    "K.H-Förster", "N'gal" = "Ngal"; RC5-044)."""
    s = unicodedata.normalize("NFKD", nome.replace("ß", "ss")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[-.' ]", "", s)


def unificar(tabelas: dict) -> dict[tuple, str]:
    """(clube, nome) -> grafia única do jogador no clube, pelos gols, cartões e artilheiros do pacote (RC4-015)."""
    grupos: dict[tuple, Counter] = defaultdict(Counter)
    for t in ("gols", "cartoes", "artilheiros"):
        for l in tabelas.get(t) or []:
            j = nome_jogador(l.get("jogador"))
            if j and l.get("clube"):
                grupos[(l["clube"], _sem_acento(j))][j] += 1
    troca = {}
    for (clube, chave), cont in grupos.items():
        if len(cont) < 2 or (clube, chave) in DOIS_JOGADORES:
            continue
        # mais acentos; depois sem defeito de digitação (inicial minúscula, "CIncala"); depois a mais usada
        alvo = max(cont, key=lambda n: (sum(not c.isascii() for c in n), -(n[:1].islower() + len(re.findall(r"[A-Z]{2}[a-z]", n))),
                                        cont[n], n))
        troca.update({(clube, n): alvo for n in cont if n != alvo})
    return troca
