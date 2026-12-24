"""Identidade dos clubes da liga iraniana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome atual do clube, na grafia mais comum (Esteghlal, Persepolis, Tractor, Shahr Khodro), com a
cidade quando a fonte a usa para distinguir (Pas Tehran, Esteghlal Ahvaz, Mes Kerman). Clube antigo homônimo de um
atual leva o ano de fundação ou o da primeira temporada (Paykan (1967), Pas Hamedan (1970)).

Identidade (plano único: na mesma cidade, a troca de nome é o mesmo clube; mudança de cidade, compra de vaga e refundação
geram outro clube). Decisões do Guilherme (02/12/2026): Taj = Esteghlal; Persepolis = Piroozi; Pas Tehran ≠ Pas Hamedan;
Saba Battery ≠ Saba Qom; Esteghlal Ahvaz ≠ Esteghlal Khuzestan; Saipa continua (só mandava jogos em Karaj). Do agente,
pelos artigos dos clubes na Wikipédia em inglês (data/coleta/irn-1/wikipedia/clubes/, consulta de 02/12/2026):
- Paykan (1967) ≠ Paykan: o de 1967 jogou a Local League de 1970/71 e foi desfeito em 1970 (os jogadores foram para o
  Persepolis, que entrou no lugar dele na fase final); o atual voltou em 2000 comprando as cotas do Bahman. O Paykan
  atual passou 2008-2012 em Qazvin e joga em Qods (Grande Tehran) desde 2013, com o mesmo nome e dono (Iran Khodro):
  um clube só, com a cidade de cada época na observação da classificação (decisão do Guilherme de 09/12/2026, D-29 b,
  pela regra nova D-29 a: mudança de cidade do mesmo clube = mesmo clube; CIDADE_POR_ANO);
- Saba Battery (Tehran) até 2007/08 e Saba Qom de 2008/09 em diante (mudou para Qom em 2008 e trocou de nome);
- Esteghlal Rasht = Taj Rasht (1960) = Abouzar Rasht (1975): troca de nome em Rasht; vendeu a vaga ao Pegah em 2002 e foi
  desfeito: o Pegah Gilan (2002) é outro clube, e o Damash Gilan é o Pegah com outro nome (2008). Confirmado em
  24/12/2026 pelo Hamshahri ("آشنایی با باشگاه داماش گیلان", 25/10/2007, a fonte do artigo do Damash): o Pegah "foi
  fundado com a compra da vaga (امتیاز) do Esteghlal Rasht", que foi dissolvido depois de 2001/02;
- Esteghlal Ahvaz = Taj Ahvaz (troca de nome em 1979);
- Foolad ≠ Jonoob Ahvaz: o Foolad tomou o lugar do Jonoob Ahvaz, desfeito em 1995 (a RSSSF escreve "Jonoob were renamed
  Foolad"; o artigo do Foolad diz que ele ocupou a vaga). Confirmado em 24/12/2026 pelo Hamshahri ("آشنایی با باشگاه
  فولاد خوزستان", 20/10/2008, a fonte da Wikipédia fa, que diz o contrário): o Jonoob "vendeu a licença (پروانه) ao
  Foolad em 1374 (1995)", o Foolad existia desde 1365 (1986) nas ligas de Ahvaz e "a dissolução do Jonoob" o pôs na 2ª
  divisão no lugar dele;
- Nassaji Mazandaran = Nassaji Shahi (Shahi é o nome antigo de Qaem Shahr);
- Shahr Khodro = Padideh (Mashhad, troca de nome em 2019); o Padideh comprou o Mes Sarcheshmeh e mudou de Kerman para
  Mashhad em 2013: o Mes Sarcheshmeh fica separado;
- Payam Mashhad = Payam Gach Khorasan (1992-1996) = Payam-Moghavemat = Payam Khorasan (nomes de patrocinador);
- Fajr Sepasi = Moghavemat Sepasi (2006-2011); Shahin Bushehr = Shahin Pars Jonoubi; Rah Ahan (Tehran) um só;
- Pas Hamedan (1970), o da fase regional da Local League de 1970/71 e 1971/72, ≠ Pas Hamedan, formado em 09/06/2007 com
  o time do Pas Tehran (decisão do Guilherme de 15/12/2026, RC5-120, em docs/revisao/decisoes-guilherme.md: nenhuma
  fonte liga os dois; o "fundado em 1953" da Wikipédia fa é o ano do Pas Tehran, e o artigo está na categoria "clubes
  fundados em 2007"; Wikipédia en e Hamshahri de 02/09/2007). A junção de e0afcd3a foi desfeita;
- Bahman (Karaj, 1994-2000) um só (a RSSSF ora escreve Tehran, ora Karaj); Kheybar Khorramabad (1984) um só;
- Siah Jamegan: o ogol chama de "Mashhad FC" em 2016/17 e 2017/18;
- "Aluminium" (RSSSF, sem cidade): o Aluminium Hormozgan em 2012/13 e o Aluminium Arak de 2020/21 em diante.

CLUBES: nome de exibição -> (cidade, província). REGRAS: (regex sobre a grafia normalizada, sem "FC"/"SC"/"Club", em
minúsculas, com hífen, ponto e parênteses trocados por espaço) -> nome. POR_ANO: grafias que dependem da temporada. Grafia
sem regra é erro (de propósito).
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, tuple[str, str]] = {
    # Tehran
    "Esteghlal": ("Tehran", "Tehran"),
    "Persepolis": ("Tehran", "Tehran"),
    "Pas Tehran": ("Tehran", "Tehran"),
    "Paykan": ("Qods", "Tehran"),   # Tehran até 2008 e em 2012/13, Qazvin 2008-2012, Qods desde 2013 (CIDADE_POR_ANO)
    "Paykan (1967)": ("Tehran", "Tehran"),
    "Saipa": ("Tehran", "Tehran"),
    "Saba Battery": ("Tehran", "Tehran"),
    "Rah Ahan": ("Tehran", "Tehran"),
    "Steel Azin": ("Tehran", "Tehran"),
    "Naft Tehran": ("Tehran", "Tehran"),
    "Havadar": ("Tehran", "Tehran"),
    "Bank Melli": ("Tehran", "Tehran"),
    "Bank Tejarat": ("Tehran", "Tehran"),
    "Bank Sepah": ("Tehran", "Tehran"),
    "Keshavarz": ("Tehran", "Tehran"),
    "Ararat": ("Tehran", "Tehran"),
    "Pars Khodro": ("Tehran", "Tehran"),
    "Daraei": ("Tehran", "Tehran"),
    "Homa": ("Tehran", "Tehran"),
    "Shahbaz": ("Tehran", "Tehran"),
    "Oghab": ("Tehran", "Tehran"),
    "Bargh Tehran": ("Tehran", "Tehran"),
    "Bahman": ("Karaj", "Alborz"),
    # Isfahan
    "Sepahan": ("Isfahan", "Isfahan"),
    "Zob Ahan": ("Fooladshahr", "Isfahan"),
    "Polyacryl": ("Isfahan", "Isfahan"),
    "Tam Isfahan": ("Isfahan", "Isfahan"),
    "Khane Javanan Isfahan": ("Isfahan", "Isfahan"),
    "Javanan Isfahan": ("Isfahan", "Isfahan"),
    # Azerbaijão Oriental e Ocidental
    "Tractor": ("Tabriz", "Azerbaijão Oriental"),
    "Machine Sazi": ("Tabriz", "Azerbaijão Oriental"),
    "Shahrdari Tabriz": ("Tabriz", "Azerbaijão Oriental"),
    "Gostaresh Foolad": ("Tabriz", "Azerbaijão Oriental"),
    "Taj Tabriz": ("Tabriz", "Azerbaijão Oriental"),
    "Sahand Tabriz": ("Tabriz", "Azerbaijão Oriental"),
    "Pakdis Urmia": ("Urmia", "Azerbaijão Ocidental"),
    "Perspolis Rezaiyeh": ("Urmia", "Azerbaijão Ocidental"),
    # Khuzestan
    "Foolad": ("Ahvaz", "Khuzestan"),
    "Jonoob Ahvaz": ("Ahvaz", "Khuzestan"),
    "Esteghlal Ahvaz": ("Ahvaz", "Khuzestan"),
    "Esteghlal Khuzestan": ("Ahvaz", "Khuzestan"),
    "Navard Ahvaz": ("Ahvaz", "Khuzestan"),
    "Niru Ahvaz": ("Ahvaz", "Khuzestan"),
    "Ab-o-Bargh Ahvaz": ("Ahvaz", "Khuzestan"),
    "Sanat Naft": ("Abadan", "Khuzestan"),
    "Taj Abadan": ("Abadan", "Khuzestan"),
    "Kargar Abadan": ("Abadan", "Khuzestan"),
    "Jam Abadan": ("Abadan", "Khuzestan"),
    "Rastakhiz Khorramshahr": ("Khorramshahr", "Khuzestan"),
    "Naft Masjed Soleyman": ("Masjed Soleyman", "Khuzestan"),
    "Taj Masjed Soleyman": ("Masjed Soleyman", "Khuzestan"),
    # Gilan e Mazandaran
    "Malavan": ("Bandar Anzali", "Gilan"),
    "Shahrdari Bandar Anzali": ("Bandar Anzali", "Gilan"),
    "Giv Bandar Pahlavi": ("Bandar Anzali", "Gilan"),
    "Arash Bandar Anzali": ("Bandar Anzali", "Gilan"),
    "Esteghlal Rasht": ("Rasht", "Gilan"),
    "Damash Gilan": ("Rasht", "Gilan"),
    "Sepidrood": ("Rasht", "Gilan"),
    "Chooka Talesh": ("Talesh", "Gilan"),
    "Sam Lahijan": ("Lahijan", "Gilan"),
    "Nassaji Mazandaran": ("Qaem Shahr", "Mazandaran"),
    "Naft Qaem Shahr": ("Qaem Shahr", "Mazandaran"),
    "Qods Sari": ("Sari", "Mazandaran"),
    "Vahdat Sari": ("Sari", "Mazandaran"),
    "Shahrdari Sari": ("Sari", "Mazandaran"),   # "Sha. Sari" na RSSSF; شهرداری ساری na Wikipédia fa (Qods League 1989/90)
    "Shamoushak": ("Noshahr", "Mazandaran"),
    "Irsotter Noshahr": ("Noshahr", "Mazandaran"),
    "Taj Noshahr": ("Noshahr", "Mazandaran"),
    "Taj Gonbad": ("Gonbad-e Kavus", "Golestan"),
    # Khorasan
    "Aboomoslem": ("Mashhad", "Khorasan Razavi"),
    "Payam Mashhad": ("Mashhad", "Khorasan Razavi"),
    "Shahr Khodro": ("Mashhad", "Khorasan Razavi"),
    "Siah Jamegan": ("Mashhad", "Khorasan Razavi"),
    "Arya Mashhad": ("Mashhad", "Khorasan Razavi"),
    "Pas Mashhad": ("Mashhad", "Khorasan Razavi"),
    # Fars, Bushehr, Hormozgan, Kerman, Yazd
    "Bargh Shiraz": ("Shiraz", "Fars"),
    "Fajr Sepasi": ("Shiraz", "Fars"),
    "Koma Shiraz": ("Shiraz", "Fars"),
    "Taj Shiraz": ("Shiraz", "Fars"),
    "Pars Jonoubi Jam": ("Jam", "Bushehr"),
    "Shahin Bushehr": ("Bushehr", "Bushehr"),
    "Pas Bushehr": ("Bushehr", "Bushehr"),
    "Aluminium Hormozgan": ("Bandar Abbas", "Hormozgan"),
    "Kaveh Bandar Abbas": ("Bandar Abbas", "Hormozgan"),
    "Pas Bandar Abbas": ("Bandar Abbas", "Hormozgan"),
    "Mes Kerman": ("Kerman", "Kerman"),
    "Rah Kerman": ("Kerman", "Kerman"),
    "Anestito Kerman": ("Kerman", "Kerman"),
    "Mes Sarcheshmeh": ("Sarcheshmeh", "Kerman"),
    "Mes Rafsanjan": ("Rafsanjan", "Kerman"),
    "Gol Gohar": ("Sirjan", "Kerman"),
    "Shahid Ghandi": ("Yazd", "Yazd"),
    "Esteghamat Yazd": ("Yazd", "Yazd"),
    "Chadormalou": ("Ardakan", "Yazd"),
    # oeste e centro
    "Pas Hamedan": ("Hamedan", "Hamedan"),
    "Pas Hamedan (1970)": ("Hamedan", "Hamedan"),
    "Shirin Faraz": ("Kermanshah", "Kermanshah"),
    "Pas Kermanshah": ("Kermanshah", "Kermanshah"),
    "Taj Sanandaj": ("Sanandaj", "Curdistão"),
    "Kheybar Khorramabad": ("Khorramabad", "Lorestan"),
    "Taj Khorramabad": ("Khorramabad", "Lorestan"),
    "Pas Borujerd": ("Borujerd", "Lorestan"),
    "Gahar Zagros": ("Dorud", "Lorestan"),
    "Taj Kohgiluyeh": ("Yasuj", "Kohgiluyeh e Boyer-Ahmad"),
    "Aluminium Arak": ("Arak", "Markazi"),
    "Gostaresh Arak": ("Arak", "Markazi"),
    "Saba Qom": ("Qom", "Qom"),
    "Shams Azar": ("Qazvin", "Qazvin"),
}

REGRAS: list[tuple[str, str]] = [
    # antes das regras gerais (nomes que começam igual)
    (r"^(perspolis|persepolis) rez[ae]i?y?eh$", "Perspolis Rezaiyeh"),
    (r"^bargh tehran$", "Bargh Tehran"),
    (r"^gostaresh arak$", "Gostaresh Arak"),
    (r"^aluminium hormozgan( bandar abbas)?$", "Aluminium Hormozgan"),
    (r"^mes (sarcheshmeh?)$", "Mes Sarcheshmeh"),
    (r"^mes rafsanjan$", "Mes Rafsanjan"),
    (r"^naft (ms|masjed soleyman)$", "Naft Masjed Soleyman"),
    (r"^naft ghaemshahr$", "Naft Qaem Shahr"),
    (r"^(esteghlal a|esteghlal ah|esteghlal ahvaz|est ahavaz|est ahvaz|estehglal a|estehlal a|taj ahvaz)$", "Esteghlal Ahvaz"),
    (r"^(esteghlal kh|esteghlal khuzestan( ahvaz)?|esteghlal khozestan)$", "Esteghlal Khuzestan"),
    (r"^(esteghlal r|esteghlal rasht|taj rasht|taj tascht)$", "Esteghlal Rasht"),   # "Taj Tascht": erro da RSSSF (iran70)
    (r"^(sh bandar anzali|shahrdari bandar anzali)$", "Shahrdari Bandar Anzali"),
    (r"^payam( mashhad| mashad| khorasan( mashhad)?| gach khorasan| moghavemat( mashad)?)?$", "Payam Mashhad"),
    # grandes
    (r"^(taj|taj tehran|esteghlal|esteghlal tehran|esteghlal t|estaghlal t|esteghal t)$", "Esteghlal"),
    (r"^(persepolis|perspolis|piroozi|pirouzi)( tehran)?$", "Persepolis"),
    (r"^(paas|pas)( tehran)?$", "Pas Tehran"),
    (r"^(hamadan paas( hamadan)?|pas hamedan)$", "Pas Hamedan"),
    (r"^(paykan|peykan)( tehran)?$", "Paykan"),
    (r"^(saipa|saypa)( tehran| karadj| karaj)?$", "Saipa"),
    (r"^sepahan( isfahan| esfahan)?$", "Sepahan"),
    (r"^zob ahan( isfahan| esfahan)?$", "Zob Ahan"),
    (r"^(teraktor ?sazi|tractor sazi|tractor)( tabriz)?$", "Tractor"),
    (r"^(machine|mashin) ?sazi( tabriz)?$", "Machine Sazi"),
    (r"^malavan( (bandar )?(e )?anzali| enzali)?$", "Malavan"),
    (r"^sanat ?naft( abadan)?$", "Sanat Naft"),
    (r"^(foolad|foulad)( ahvaz| khuzestan( ahvaz)?)?$", "Foolad"),
    (r"^jonoob( ahvaz)?$", "Jonoob Ahvaz"),
    (r"^(damash( gilan| guilan)?|pegah( gilan)?)( rasht)?$", "Damash Gilan"),
    (r"^(aboo ?moslem|abumoslem)( mashhad)?$", "Aboomoslem"),
    (r"^bargh( shiraz)?$", "Bargh Shiraz"),
    (r"^((fajr|fahr) ?sepasi|moghavemat( sepasi)?)( shiraz)?$", "Fajr Sepasi"),
    (r"^shahin( bushehr)?$", "Shahin Bushehr"),
    (r"^mes( kerman)?$", "Mes Kerman"),
    (r"^(rah ?ahan|rahahan)( tehran| ssc)?$", "Rah Ahan"),
    (r"^steel ?azin( tehran)?$", "Steel Azin"),
    (r"^naft( tehran| t)?$", "Naft Tehran"),
    (r"^nassaji( mazandaran| shahi)?$", "Nassaji Mazandaran"),
    (r"^sepidrood( rasht)?$", "Sepidrood"),
    (r"^gol gohar( sirjan)?$", "Gol Gohar"),
    (r"^havadar( eslamshahr)?$", "Havadar"),
    (r"^kheybar( khorramabad)?$", "Kheybar Khorramabad"),
    (r"^chadormalou( ardakan)?$", "Chadormalou"),
    (r"^shams ?azar( qazvin)?$", "Shams Azar"),
    (r"^aluminium( arak)?$", "Aluminium Arak"),
    (r"^gahar zagros( karadj)?$", "Gahar Zagros"),
    (r"^(shahid )?ghandi( yazd)?$", "Shahid Ghandi"),
    (r"^shirin ?faraz( kermanshah)?$", "Shirin Faraz"),
    (r"^(shamoushak|shemooshak|shemoshak|shemushack)( noshahr| nawshahr)?$", "Shamoushak"),
    (r"^irsotter( noshahr)?$", "Irsotter Noshahr"),
    (r"^shahrdari( tabriz)?$", "Shahrdari Tabriz"),
    (r"^gostaresh( foolad)?( tabriz)?$", "Gostaresh Foolad"),
    (r"^(padideh|shahr khodrou?)( mashhad)?$", "Shahr Khodro"),
    (r"^(siah jamegan( mashhad)?|mashhad)$", "Siah Jamegan"),   # "Mashhad FC" no ogol (2016/17 e 2017/18)
    (r"^pars jonoubi( jam)?$", "Pars Jonoubi Jam"),
    (r"^bahman( tehran| karaj| karadj)?$", "Bahman"),
    (r"^keshavarz( tehran)?$", "Keshavarz"),
    (r"^(polyacryl|poly ?akril)( esfahan| isfahan)?$", "Polyacryl"),
    (r"^chooka( talesh)?$", "Chooka Talesh"),
    (r"^ararat( tehran)?$", "Ararat"),
    (r"^(bank ?melli( tehran)?|melli bank)$", "Bank Melli"),
    (r"^bank tejarat$", "Bank Tejarat"),
    (r"^bank sepah$", "Bank Sepah"),
    (r"^pars khodro$", "Pars Khodro"),
    (r"^qods sari$", "Qods Sari"),
    (r"^vahdat sari$", "Vahdat Sari"),
    (r"^koma shiraz$", "Koma Shiraz"),
    (r"^daraei$", "Daraei"),
    (r"^homa$", "Homa"),
    (r"^shahbaz$", "Shahbaz"),
    (r"^oghab( tehran)?$", "Oghab"),
    (r"^navard ahvaz$", "Navard Ahvaz"),
    (r"^niru( ahvaz)?$", "Niru Ahvaz"),
    (r"^ab o barghe ahvaz$", "Ab-o-Bargh Ahvaz"),
    (r"^rastakhiz khoramshahr$", "Rastakhiz Khorramshahr"),
    (r"^esteghamat yazd$", "Esteghamat Yazd"),
    (r"^kaveh bandar abas$", "Kaveh Bandar Abbas"),
    (r"^tam isfahan$", "Tam Isfahan"),
    (r"^(sha|shahrdari) sari$", "Shahrdari Sari"),
    (r"^pas bushehr$", "Pas Bushehr"),
    (r"^pakdis uromiah$", "Pakdis Urmia"),
    # Local League (1970/71 e 1971/72)
    (r"^taj abadan$", "Taj Abadan"),
    (r"^rah kerman$", "Rah Kerman"),
    (r"^khane ja[vn]a[vn]an isfahan$", "Khane Javanan Isfahan"),
    (r"^arash bandar anzali$", "Arash Bandar Anzali"),
    (r"^kargar abadan$", "Kargar Abadan"),
    (r"^give? bandar pahlavi$", "Giv Bandar Pahlavi"),
    (r"^taj gonbad$", "Taj Gonbad"),
    (r"^arya mashhad$", "Arya Mashhad"),
    (r"^taj khorramabad$", "Taj Khorramabad"),
    (r"^taj tabriz$", "Taj Tabriz"),
    (r"^pas mashhad$", "Pas Mashhad"),
    (r"^taj kohgil(oye|ove|uyet|uyeh)$", "Taj Kohgiluyeh"),
    (r"^java[nh]an isfahan$", "Javanan Isfahan"),
    (r"^taj shiraz$", "Taj Shiraz"),
    (r"^sahand tabriz$", "Sahand Tabriz"),
    (r"^taj noshahr$", "Taj Noshahr"),
    (r"^taj masjed soleyman$", "Taj Masjed Soleyman"),
    (r"^taj sanandaj$", "Taj Sanandaj"),
    (r"^pas kermanshah$", "Pas Kermanshah"),
    (r"^pas borojerd$", "Pas Borujerd"),
    (r"^jam abadan$", "Jam Abadan"),
    (r"^anestito kerman$", "Anestito Kerman"),
    (r"^pas bandar abbas$", "Pas Bandar Abbas"),
    (r"^sam lahijan$", "Sam Lahijan"),
]

# cidade de cada época do clube que mudou de cidade (regra D-29 a): clube -> [(1º ano, último ano, cidade)], anos = ano
# em que a temporada termina; vai na observação da classificação
CIDADE_POR_ANO: dict[str, list[tuple[int, int, str]]] = {
    "Paykan": [(2001, 2008, "Tehran"), (2009, 2012, "Qazvin"), (2013, 2013, "Tehran"), (2014, 9999, "Qods")],
}

# grafia -> (nome até o ano, nome depois); ano = ano em que a temporada termina
POR_ANO: dict[str, tuple[int, str, str]] = {
    "Pas Hamedan": (1972, "Pas Hamedan (1970)", "Pas Hamedan"),
    "Paykan": (1971, "Paykan (1967)", "Paykan"),
    "Saba": (2008, "Saba Battery", "Saba Qom"),
    "Aluminium Arak": (2013, "Aluminium Hormozgan", "Aluminium Arak"),   # "Aluminium" curto da RSSSF em 2012/13
}
SABA = r"^saba( batry| battery)?( tehran| qom)?$|^saba qom$"


def chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"[-().'/]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return re.sub(r"\s+\b(fc|sc|club)$", "", s).strip()


def clube(nome: str, fim: int | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada que termina em `fim` (sem `fim`: o clube de hoje)."""
    k = chave(nome)
    c = "Saba" if re.search(SABA, k) else next((c for rx, c in REGRAS if re.search(rx, k)), None)
    if c in POR_ANO:
        ate, antes, depois = POR_ANO[c]
        return antes if fim is not None and fim <= ate else depois
    return c


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for n in sys.argv[1:]:
        print(n, "->", clube(n))
