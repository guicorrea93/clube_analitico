"""Identidade dos clubes da liga indonésia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o do artigo do clube na Wikipédia em inglês, sem "F.C." e sem o patrocinador do ano ("Persib Bandung",
"PSM Makassar", "Arema", "Bali United"); os da Galatama sem artigo, como a RSSSF ("Warna Agung", "Jayakarta"). A RSSSF
escreve o nome curto com a cidade entre parênteses ("Persib (Bandung)", "PSIS (Semarang)") e as listas das rodadas
abreviam ("Persija P", "Semen P", "Pupuk K", "PSM Ujungp."): a chave tira os acentos, a cidade entre parênteses (menos
em "Persiba (Bantul)") e o "FC".

Identidade (regra D-29 a: (1) mudança de cidade do mesmo clube = mesmo clube; (2) compra de vaga ou de franquia que
cria time novo, e refundação = outro clube; (3) troca só de nome na mesma cidade = mesmo clube; (4) fusão = continuação
quando o clube resultante assume a história de um dos dois). Do agente, pelos artigos dos clubes na Wikipédia em inglês
e em indonésio (data/coleta/idn-1/wikipedia/clubes/, consulta de 23/12/2026) e pelas notas da RSSSF; como critério, a
compra seguida de nome novo e de data de fundação nova ("founded 2015") é time novo (2); a compra do clube que guarda o
nome ou a fundação antiga é o mesmo clube (1):
- mudança de cidade, o mesmo clube: Mitra Kukar = NIAC Mitra (Surabaya, 1979) = Mitra (1990/92) = Mitra Surabaya (até
  1999) = Mitra Kalteng Putra (Palangkaraya) = Mitra Kukar (Tenggarong; o artigo: "founded in 1979 as NIAC Mitra"; o
  dono novo comprou o clube em 2005); Mataram Putra = Perkesa '78 (Bogor, 1978) = Perkesa Utama/Perkesa 78 (Sidoarjo,
  1980) = Perkesa Mataram (Yogyakarta, 1987) = Mataram Putra (1992) = Mataram Indocement (1994) = Indocement Putra
  Cirebon (1997; o artigo da Wikipédia em indonésio); Yanita Utama = Jaka Utama (Tanjungkarang, Lampung, 1979; comprado
  por um empresário de Bogor e renomeado em 1983); Krama Yudha Tiga Berlian (Palembang, 1985; Bekasi em 1990; dissolvido
  em julho de 1991, no meio da Galatama 1990/92); Arseto (Jakarta, 1978; Solo em 1983); Sari Bumi Raya (Bandung;
  Yogyakarta em 1980); Warna Agung (Jakarta; Bengkulu de 1986 a 1989); Deltras = Gelora Dewata '89 (Denpasar, 1989) =
  Gelora Delta Putra (Sidoarjo, 2001) = Deltras/Delta Putra Sidoarjo; Pelita Jaya (Jakarta, 1986) = Pelita Mastrans (1997)
  = Pelita Jakarta = Pelita Bakrie (1998) = Pelita Solo (2000) = Pelita Krakatau Steel (Cilegon, 2002) = Pelita Jaya
  Purwakarta (2006) = Pelita Jabar (Bandung, 2008) = Pelita Jaya Karawang/Jawa Barat (2009) = Pelita Bandung Raya (2012) =
  Persipasi Bandung Raya (Bekasi, 2015); Persijatim (Jakarta Timur) = Jakarta FC (2001) = Persijatim Solo FC (Solo, 2002;
  "Solo FC" na RSSSF de 2003); Persegi (Gianyar; Mojokerto em 2006; Bali em 2007, Persegi Bali FC: RSSSF "Persegi
  relocated from Gianyar to Mojokerto", "relocated again for 2007"); Badak Lampung = Perseru Serui (Serui, 1970; comprado
  e levado para Bandar Lampung em 2019, o artigo: "established in 1970 as Perseru Serui"); Bhayangkara (Surabaya, 2016;
  Bekasi em 2017; Jakarta de 2018 a 2023/24; Bandar Lampung em 2025/26);
- troca de nome, o mesmo clube: Bontang = Pupuk Kaltim = PKT Bontang (1988; "Bontang FC" em 2009); Putra Samarinda =
  Putra Mahakam (Samarinda, 1989, "Pusam") = Persisam Putra Samarinda (2003: a fusão com o Persisam usou a licença e o nome
  do Pusam, e o clube voltou a se chamar Putra Samarinda em 2014); Arema = Arema Malang = Arema Indonesia (a da ISL) =
  Arema Cronus = Arema FC (as duas facções de 2011-2015 se juntaram como Arema Cronus em 2016; a da ISL é a que fica);
  Assyabaab = ASGG (Assyabaab Salim Grup Galatama) = ASGS = Assyabaab SGS; Palu Putra = Palu Iradat Putra; Bandung Raya =
  Mastrans Bandung Raya (1995/96); Persema Malang = Malang United (2001, depois da metade do campeonato); Persikabo 1973 =
  PS TNI (2015) = PS TIRA (Bantul, 2018) = TIRA-Persikabo (Bogor, 2019, a fusão com o Persikabo de 1973, que manteve a
  vaga e o clube do PS TIRA) = Persikabo 1973 (2020); Gresik United = Persegres Gresik United (2016-2017); Persepam Madura
  Utama = Persepam Madura United (2013-2014);
- fusão que continua um clube (regra 4): Gresik United = Petrokimia Putra (Gresik, 20/05/1988; "Petrokimia (Gresik)" em
  2005, o campeão de 2002): em dezembro de 2005 o Petrokimia "meleburkan diri dengan Persegres Gresik menjadi ... Gresik
  United" (a id, "PS Petrokimia Putra Gresik"; a liga, ligaindonesia.com de 22/11/2005, "Petrokimia-Persegres Merger",
  web.archive.org/web/20141204190651/...), e o Gresik United assume a história do Petrokimia: a id "Gresik United FC"
  diz "founded 20 Mei 1988 sebagai Petrokimia Gresik" e começa a história no Petrokimia, com o título de 2002; a en,
  "The club was founded as Petrokimia Putra Gresik, which was established on 20 May 1988", conta em Honours "Liga
  Indonesia Premier Division Champions (1): 2002"; o apelido "Kebo Giras" é o do Petrokimia. A frase "established to
  replace" os dois e o infobox da en com "2005" ficam como contraponto; a RSSSF conta os dois à parte (decisão do
  Guilherme de 24/12/2026). O Persegres Gresik continua à parte (o Gresik United não assume a história dele);
- outro clube (compra de vaga ou de franquia, refundação): Krama Yudha Tiga Berlian ≠ Yanita Utama (RSSSF: "replaced
  champions Yanita Utama, who had been dissolved"); Sriwijaya (Palembang, fundado em 23/10/2004, quando o governo de
  Sumatra do Sul comprou o Persijatim Solo) ≠ Persijatim (o artigo do Sriwijaya diz "historically founded in 1976 as
  Persijatim"; conferido em 24/12/2026: a en, "founded on 23 October 2004 ... after the Government of South Sumatra ...
  bought the debt-ridden Persijatim Solo FC", e a id, "dibeli oleh Pemerintah Provinsi Sumatera Selatan dan diganti
  namanya": dono novo, cidade nova e fundação nova, regra 2); Bali United (fundado em 14/02/2015, com a compra do Putra
  Samarinda e a mudança para Gianyar) ≠ Putra Samarinda (conferido em 24/12/2026: a en, "established on 14 February 2015
  following the acquisition of Putra Samarinda", "sold the club to businessman Pieter Tanuri", e a id, "diambil alih"
  com a empresa nova PT Bali Bintang Sejahtera: dono, empresa e cidade novos, regra 2); Madura United (2016, com a
  compra do Persipasi Bandung Raya e a mudança para Pamekasan: "the current form of the club was established on 10
  January 2016") ≠ Pelita Jaya (conferido em 24/12/2026: a id diz que em 10/01/2016 o dono do Persipasi Bandung Raya
  "menjual lisensi klubnya" (vendeu a licença do clube) a Achsanul Qosasi: compra de vaga, regra 2; o artigo en conta
  os 3 títulos da Galatama do Pelita no Madura, a linhagem que o clube reivindica); Borneo Samarinda
  (Pusamania Borneo, 2014, com a vaga comprada do Perseba Bangkalan) ≠ Putra Samarinda; Bhayangkara (a facção que comprou
  o Persikubar em 2010 e jogou a ISL de 2014 e 2015 como "Persebaya"; Bonek FC, Surabaya United, Bhayangkara Surabaya
  United em 2016) ≠ Persebaya Surabaya (o de 1927, reconhecido pela PSSI em 2017); Persikabo 1973 (o PS TNI comprou o
  Persiram Raja Ampat em 2016; conferido em 24/12/2026: a id, "guna mendapatkan lisensi klub sepak bola profesional,
  klub PS TNI secara resmi mengakuisisi Persiram Raja Ampat" (para ter a licença profissional, o PS TNI, fundado em
  2015, comprou o Persiram), e a en, "acquired Persiram Raja Ampat ... for a cost of 17 billion rupiah": compra de
  vaga, regra 2) ≠ Persiram Raja Ampat; Persikabo Bogor (o de 1973, até 2007 na 1ª divisão) ≠ Persikabo
  1973; Gresik United (a fusão de 2005 do Petrokimia Putra com o Persegres, que continua o Petrokimia) ≠ Persegres
  Gresik; Persiba Bantul ≠ Persiba Balikpapan.
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, província, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    # Galatama (1979-1994)
    "Warna Agung": ("Jakarta", "Jakarta", "IDN"),
    "Jayakarta": ("Jakarta", "Jakarta", "IDN"),
    "Indonesia Muda": ("Jakarta", "Jakarta", "IDN"),
    "Mitra Kukar": ("Tenggarong", "Kalimantan Oriental", "IDN"),
    "Pardedetex": ("Medan", "Sumatra do Norte", "IDN"),
    "Yanita Utama": ("Bogor", "Java Ocidental", "IDN"),
    "Mataram Putra": ("Yogyakarta", "Yogyakarta", "IDN"),
    "Arseto": ("Solo", "Java Central", "IDN"),
    "Tunas Inti": ("Jakarta", "Jakarta", "IDN"),
    "Sari Bumi Raya": ("Yogyakarta", "Yogyakarta", "IDN"),
    "Cahaya Kita": ("Jakarta", "Jakarta", "IDN"),
    "Tidar Sakti": ("Magelang", "Java Central", "IDN"),
    "Buana Putra": ("Jakarta", "Jakarta", "IDN"),
    "BBSA Tama": ("Jakarta", "Jakarta", "IDN"),
    "Mercu Buana": ("Medan", "Sumatra do Norte", "IDN"),
    "Makassar Utama": ("Makassar", "Sulawesi do Sul", "IDN"),
    "UMS 80": ("Jakarta", "Jakarta", "IDN"),
    "Angkasa": ("Bekasi", "Java Ocidental", "IDN"),
    "Bintang Timur": ("Cirebon", "Java Ocidental", "IDN"),
    "Semen Padang": ("Padang", "Sumatra Ocidental", "IDN"),
    "Tempo Utama": ("Bandung", "Java Ocidental", "IDN"),
    "Caprina": ("Denpasar", "Bali", "IDN"),
    "Bima Kencana": ("Makassar", "Sulawesi do Sul", "IDN"),
    "Bali Yudha": ("Denpasar", "Bali", "IDN"),
    "Krama Yudha Tiga Berlian": ("Bekasi", "Java Ocidental", "IDN"),
    "Pelita Jaya": ("Bandung", "Java Ocidental", "IDN"),
    "Arema": ("Malang", "Java Oriental", "IDN"),
    "Palu Putra": ("Palu", "Sulawesi Central", "IDN"),
    "Medan Jaya": ("Medan", "Sumatra do Norte", "IDN"),
    "Pusri": ("Palembang", "Sumatra do Sul", "IDN"),
    "Lampung Putra": ("Bandar Lampung", "Lampung", "IDN"),
    "Bandung Raya": ("Bandung", "Java Ocidental", "IDN"),
    "Bontang": ("Bontang", "Kalimantan Oriental", "IDN"),
    "BPD Jateng": ("Semarang", "Java Central", "IDN"),
    "Barito Putera": ("Banjarmasin", "Kalimantan do Sul", "IDN"),
    "Deltras": ("Sidoarjo", "Java Oriental", "IDN"),
    "Putra Samarinda": ("Samarinda", "Kalimantan Oriental", "IDN"),
    "Assyabaab": ("Surabaya", "Java Oriental", "IDN"),
    "Bentoel Galatama": ("Jember", "Java Oriental", "IDN"),
    "Gajah Mungkur Muria Tama": ("Kudus", "Java Central", "IDN"),
    "Aceh Putra": ("Lhokseumawe", "Aceh", "IDN"),
    # Liga Indonesia, ISL e Liga 1 (1994/95 em diante)
    "Persib Bandung": ("Bandung", "Java Ocidental", "IDN"),
    "Persija Jakarta": ("Jakarta", "Jakarta", "IDN"),
    "PSMS Medan": ("Medan", "Sumatra do Norte", "IDN"),
    "Persebaya Surabaya": ("Surabaya", "Java Oriental", "IDN"),
    "PSM Makassar": ("Makassar", "Sulawesi do Sul", "IDN"),
    "Persipura Jayapura": ("Jayapura", "Papua", "IDN"),
    "PSIS Semarang": ("Semarang", "Java Central", "IDN"),
    "Persiraja Banda Aceh": ("Banda Aceh", "Aceh", "IDN"),
    "Persita Tangerang": ("Tangerang", "Banten", "IDN"),
    "PSDS Deli Serdang": ("Lubuk Pakam", "Sumatra do Norte", "IDN"),
    "Persiku Kudus": ("Kudus", "Java Central", "IDN"),
    "PS Bengkulu": ("Bengkulu", "Bengkulu", "IDN"),
    "Persijatim": ("Jakarta", "Jakarta", "IDN"),
    "Persema Malang": ("Malang", "Java Oriental", "IDN"),
    "PSIR Rembang": ("Rembang", "Java Central", "IDN"),
    "PSIM Yogyakarta": ("Yogyakarta", "Yogyakarta", "IDN"),
    "Persiba Balikpapan": ("Balikpapan", "Kalimantan Oriental", "IDN"),
    "Persegres Gresik": ("Gresik", "Java Oriental", "IDN"),
    "Persikab Bandung": ("Soreang", "Java Ocidental", "IDN"),
    "Persma Manado": ("Manado", "Sulawesi do Norte", "IDN"),
    "PSB Bogor": ("Bogor", "Java Ocidental", "IDN"),
    "PSP Padang": ("Padang", "Sumatra Ocidental", "IDN"),
    "PSBL Bandar Lampung": ("Bandar Lampung", "Lampung", "IDN"),
    "Persedikab Kediri": ("Kediri", "Java Oriental", "IDN"),
    "Persikabo Bogor": ("Cibinong", "Java Ocidental", "IDN"),
    "Persikota Tangerang": ("Tangerang", "Banten", "IDN"),
    "PSPS Pekanbaru": ("Pekanbaru", "Riau", "IDN"),
    "PSS Sleman": ("Sleman", "Yogyakarta", "IDN"),
    "Persijap Jepara": ("Jepara", "Java Central", "IDN"),
    "Persela Lamongan": ("Lamongan", "Java Oriental", "IDN"),
    "Perseden Denpasar": ("Denpasar", "Bali", "IDN"),
    "Persik Kediri": ("Kediri", "Java Oriental", "IDN"),
    "Persmin Minahasa": ("Tondano", "Sulawesi do Norte", "IDN"),
    "Persegi": ("Gianyar", "Bali", "IDN"),
    "Persekabpas Pasuruan": ("Pasuruan", "Java Oriental", "IDN"),
    "Persibom Bolaang Mongondow": ("Kotamobagu", "Sulawesi do Norte", "IDN"),
    "Perseman Manokwari": ("Manokwari", "Papua Ocidental", "IDN"),
    "PSSB Bireuen": ("Bireuen", "Aceh", "IDN"),
    "Persiter Ternate": ("Ternate", "Molucas do Norte", "IDN"),
    "Persiwa Wamena": ("Wamena", "Papua", "IDN"),
    "Persitara Jakarta Utara": ("Jakarta", "Jakarta", "IDN"),
    "Persis Solo": ("Solo", "Java Central", "IDN"),
    "Sriwijaya": ("Palembang", "Sumatra do Sul", "IDN"),
    "Persidafon Dafonsoro": ("Jayapura", "Papua", "IDN"),
    "Persiram Raja Ampat": ("Waisai", "Papua Sudoeste", "IDN"),
    "PSAP Sigli": ("Sigli", "Aceh", "IDN"),
    "Gresik United": ("Gresik", "Java Oriental", "IDN"),
    "Persepam Madura Utama": ("Pamekasan", "Java Oriental", "IDN"),
    "Persiba Bantul": ("Bantul", "Yogyakarta", "IDN"),
    "Badak Lampung": ("Bandar Lampung", "Lampung", "IDN"),
    "Bali United": ("Gianyar", "Bali", "IDN"),
    "Borneo Samarinda": ("Samarinda", "Kalimantan Oriental", "IDN"),
    "Madura United": ("Pamekasan", "Java Oriental", "IDN"),
    "Bhayangkara": ("Bandar Lampung", "Lampung", "IDN"),
    "Persikabo 1973": ("Cibinong", "Java Ocidental", "IDN"),
    "Kalteng Putra": ("Palangka Raya", "Kalimantan Central", "IDN"),
    "Persibo Bojonegoro": ("Bojonegoro", "Java Oriental", "IDN"),
    "Dewa United": ("Serang", "Banten", "IDN"),
    "RANS Nusantara": ("Jakarta", "Jakarta", "IDN"),
    "PSBS Biak": ("Biak", "Papua", "IDN"),
    "Malut United": ("Ternate", "Molucas do Norte", "IDN"),
}

# chave normalizada (sem acento, minúscula, sem a cidade entre parênteses e sem o "FC"; ., -, /, , e ' viram espaço)
# -> clube; as que dependem da temporada ficam em _pela_temporada
REGRAS: list[tuple[str, str]] = [
    # Galatama
    (r"^warna agung$", "Warna Agung"),
    (r"^jayakarta$", "Jayakarta"),
    (r"^indonesia muda$", "Indonesia Muda"),
    (r"^(niac mitra|mitra|mitra s|mitra surabaya|(ps )?mitra kukar)$", "Mitra Kukar"),
    (r"^pardedetex$", "Pardedetex"),
    (r"^(jaka|yanita) utama$", "Yanita Utama"),
    (r"^(perkesa 78|perkesa mataram|mataram putra|mataram indocement|indocement( cirebon)?)$", "Mataram Putra"),
    (r"^arseto$", "Arseto"),
    (r"^tunas inti$", "Tunas Inti"),
    (r"^sari bumi raya$", "Sari Bumi Raya"),
    (r"^cahaya kita$", "Cahaya Kita"),
    (r"^tidar sakti$", "Tidar Sakti"),
    (r"^buana putra$", "Buana Putra"),
    (r"^bbsa tama$", "BBSA Tama"),
    (r"^mercu buana$", "Mercu Buana"),
    (r"^makas?sar utama$", "Makassar Utama"),
    (r"^u ?m ?s 80$", "UMS 80"),
    (r"^angkasa$", "Angkasa"),
    (r"^bintang timur$", "Bintang Timur"),
    (r"^(semen( p| padang| pedang)?)$", "Semen Padang"),
    (r"^tempo utama$", "Tempo Utama"),
    (r"^caprina( bekasi)?$", "Caprina"),
    (r"^bima kencana$", "Bima Kencana"),
    (r"^bali yudha$", "Bali Yudha"),
    (r"^(krama ?yudha( tiga berlian| t b| tiga b)?|ktb)$", "Krama Yudha Tiga Berlian"),
    (r"^(pelita( jaya| jaya mastrans| mastrans| m| jakarta| bakrie| b| solo| krakatau steel| ks| jaya purwakarta| jabar|"
     r" jaya karawang| jaya jawa barat| bandung raya)?|persipasi bandung raya)$", "Pelita Jaya"),
    (r"^(arema( m| malang| indonesia| cronus( indonesia)?)?)$", "Arema"),
    (r"^palu (iradat )?putra$", "Palu Putra"),
    (r"^((ps )?medan jaya|medan j)$", "Medan Jaya"),
    (r"^pusri( palembang)?$", "Pusri"),
    (r"^lampung putra$", "Lampung Putra"),
    (r"^(mastrans )?bandung raya$", "Bandung Raya"),
    (r"^petrokimia( p| putra( putra)?)?$", "Gresik United"),   # a fusão de 2005 continua o Petrokimia (24/12/2026)
    (r"^(pkt( bontang)*|pupuk kaltim|pupuk k|bontang( pkt)?)$", "Bontang"),
    (r"^(b ?p ?d jateng|bpd jawa tengah)$", "BPD Jateng"),
    (r"^((ps )?barito( p| putra| putera)?)$", "Barito Putera"),
    (r"^(gelora( d| dewata( 89)?| delta putra)?|deltras( sidoarjo)?|delta putra sidoarjo)$", "Deltras"),
    (r"^(putra( samarinda| s| mahakam)?|p ?samarinda|pusam|samarinda|persisam( putra| putera)?( samarinda)?)$", "Putra Samarinda"),
    (r"^(assyabaab( sgs| salim gro?up( surabaya)?)?|asgg( salim grup galatama)?|asgs)$", "Assyabaab"),
    (r"^(bentoel( galatama)?|bantoel)$", "Bentoel Galatama"),
    (r"^gajah mungkur( muria tama)?$", "Gajah Mungkur Muria Tama"),
    (r"^(ps )?aceh putra$", "Aceh Putra"),
    # Liga Indonesia em diante
    (r"^persib( b| bandung)?$", "Persib Bandung"),
    (r"^persija( p| pusat| jakarta)?$", "Persija Jakarta"),
    (r"^psms( medan)?$", "PSMS Medan"),
    (r"^psm( ujungp| ujungpandang| makassar)?$", "PSM Makassar"),
    (r"^persipura( j| jayapura)?$", "Persipura Jayapura"),
    (r"^psis( semarang)?$", "PSIS Semarang"),
    (r"^persiraja( banda aceh)?$", "Persiraja Banda Aceh"),
    (r"^persita( t| tangerang)?$", "Persita Tangerang"),
    (r"^psds( deli serdang| lubuk pakam)?$", "PSDS Deli Serdang"),
    (r"^persiku( kudus)?$", "Persiku Kudus"),
    (r"^ps bengkulu$", "PS Bengkulu"),
    (r"^(persijatim( solo)?|jakarta|solo)$", "Persijatim"),
    (r"^(persema( malang)?|malang united)$", "Persema Malang"),
    (r"^psir$", "PSIR Rembang"),
    (r"^psim( yogyakarta)?$", "PSIM Yogyakarta"),
    (r"^persiba( balikpapan)?$", "Persiba Balikpapan"),
    (r"^persikab( bandung| kabupaten bandung)?$", "Persikab Bandung"),
    (r"^persma( m| manado)?$", "Persma Manado"),
    (r"^psb$", "PSB Bogor"),
    (r"^psp$", "PSP Padang"),
    (r"^psbl$", "PSBL Bandar Lampung"),
    (r"^persedikab( kediri)?$", "Persedikab Kediri"),
    (r"^persikota( kota tangerang)?$", "Persikota Tangerang"),
    (r"^psps( riau| pekanbaru)?$", "PSPS Pekanbaru"),
    (r"^pss( sleman)?$", "PSS Sleman"),
    (r"^persijap( jepara)?$", "Persijap Jepara"),
    (r"^persela( lamongan)?$", "Persela Lamongan"),
    (r"^perseden$", "Perseden Denpasar"),
    (r"^persik( kediri)?$", "Persik Kediri"),
    (r"^persmin$", "Persmin Minahasa"),
    (r"^persegi( bali)?$", "Persegi"),
    (r"^(persekab?a?pas|persikabpas)( pasuruan)?$", "Persekabpas Pasuruan"),
    (r"^persibom$", "Persibom Bolaang Mongondow"),
    (r"^perseman$", "Perseman Manokwari"),
    (r"^pssb$", "PSSB Bireuen"),
    (r"^persiter$", "Persiter Ternate"),
    (r"^persiwa( wamena)?$", "Persiwa Wamena"),
    (r"^persitara( jakarta utara)?$", "Persitara Jakarta Utara"),
    (r"^persis( solo)?$", "Persis Solo"),
    (r"^sriwijaya$", "Sriwijaya"),
    (r"^persidafon( dafonsoro)?$", "Persidafon Dafonsoro"),
    (r"^persiram( raja ampat)?$", "Persiram Raja Ampat"),
    (r"^psap( sigli)?$", "PSAP Sigli"),
    (r"^(persegres )?gresik united$", "Gresik United"),
    (r"^persepam( madura united| mu)?$", "Persepam Madura Utama"),
    (r"^(perseru( serui)?|badak lampung)$", "Badak Lampung"),
    (r"^bali united( pusam)?$", "Bali United"),
    (r"^(pusamania )?borneo( fc)?( samarinda)?$", "Borneo Samarinda"),
    (r"^madura united$", "Madura United"),
    (r"^(bhayangkara( surabaya( united)?| presisi| pi| pl)?|persebaya isl)$", "Bhayangkara"),
    (r"^(ps ?tni|ps ?tira|tira persikabo|persikabo 1973)$", "Persikabo 1973"),
    (r"^kalteng pute?ra$", "Kalteng Putra"),
    (r"^persibo( bojonegoro)?$", "Persibo Bojonegoro"),
    (r"^dewa united( banten)?$", "Dewa United"),
    (r"^rans nusantara$", "RANS Nusantara"),
    (r"^psbs$", "PSBS Biak"),
    (r"^malut united$", "Malut United"),
]


def chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower().strip()
    if re.search(r"persiba\s*\(?bantul", s):
        return "persiba bantul"
    s = re.sub(r"(\s*\([^)]*\))+\s*$", "", s)   # "Persib (Bandung)", "PSS (R)", "Arema Cronus (Malang)"
    s = re.sub(r"[.\-/,']", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\s+(fc|f c)$", "", s)
    return s


def _pela_temporada(k: str, tp: str | None) -> str | None:
    tp = tp or ""
    if k == "persiba bantul":
        return "Persiba Bantul"
    if k == "persiram" and tp >= "2016":   # o ogol de 2017 chama o PS TNI pelo nome do Persiram, cuja vaga ele comprou
        return "Persikabo 1973"
    if k == "bali united" and tp < "2015":   # o ogol chama o Putra Samarinda (Persisam) de 2009/10 pelo nome de hoje
        return "Putra Samarinda"
    if re.fullmatch(r"persebaya( surabaya)?", k):   # 2014 e 2015: o "Persebaya" da ISL é o Bhayangkara
        return "Bhayangkara" if tp in ("2014", "2015") else "Persebaya Surabaya"
    if re.fullmatch(r"persikabo( bogor| kabupaten bogor)?", k):   # de 2019 em diante: o Persikabo 1973
        return "Persikabo 1973" if tp >= "2019" else "Persikabo Bogor"
    if re.fullmatch(r"persegres( gresik)?", k):   # de 2011 em diante: o Gresik United
        return "Gresik United" if "2011" <= tp else "Persegres Gresik"
    if k in ("psb bogor",):
        return "PSB Bogor"
    if k in ("psp padang",):
        return "PSP Padang"
    if k in ("psbl bandar lampung", "psbl lampung"):
        return "PSBL Bandar Lampung"
    return None


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp`."""
    k = chave(nome)
    c = _pela_temporada(k, tp)
    if c:
        return c
    for rx, c in REGRAS:
        if re.search(rx, k):
            return c
    return None
