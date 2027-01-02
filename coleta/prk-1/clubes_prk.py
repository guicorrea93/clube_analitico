"""Identidade dos clubes da liga da Coreia do Norte: cada grafia de cada fonte (RSSSF, Wikipédia, ogol, lista de
campeões) aponta para um clube.

Nome de exibição: o nome do clube na romanização mais usada pela RSSSF e pela Wikipédia em inglês, sem "Sports Club",
"Sports Group" ou "SC" e sem os sinais do McCune-Reischauer (April 25, Amnokgang, Kigwancha, Pyongyang City,
Rimyongsu, Ryomyong, Sobaeksu, Hwaebul, Sonbong, Wolmido, Kyonggongopsong, Jebi, Kalmaegi, Mangyongbong...). Nenhum
deles existe no banco nem nos outros pacotes (conferido em 23/12/2026; o "Locomotive" dos pacotes da China e do Gabão
não é usado: o Kigwancha fica com o nome coreano). "Pyongyang City" é o nome coreano do clube (평양시체육단, "clube
esportivo da cidade de Pyongyang"), que evita a confusão com a cidade.

As grafias variam muito: Amnokgang, Amrokgang, Amrokkang; Kigwancha, Kigwanch'a, Locomotive; Pyongyang, Pyongyang
City, Pyongyang Club, Pyongyang Municipal, Pyongyang SC, P'yŏngyang City; Kyonggongop, Kyonggongopsong,
Kyonggongopson, Ministry of Light Industry, Light Industry; April 25, 25 April, 4.25 (e "24 April", erro de
digitação da RSSSF de 2014); Man'gyŏngbong, Man'gyŏnbong; Jadongcha, Chadongch'a, Chandongcha. A chave tira os
acentos, os apóstrofos, a cidade entre parênteses e o "Sports Club"/"Sports Group"/"SC"/"S.G.".

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/prk-1/wikipedia/clubes/, consulta de 23/12/2026), pela lista
de datas de fundação da RSSSF (rsssf/nkorfound.html) e pelas tabelas das temporadas, casadas pelos números:
- troca de nome, o mesmo clube:
  - April 25 = Central Sports Training School Sports Club (o artigo: fundado em 1947 ou 1949 com esse nome, rebatizado
    em 1971 ou 1972; o time do Exército, do Ministério da Defesa). A RSSSF da fundação diz "Nampo", e os artigos de
    2011 e 2014 também; a lista de campeões e o artigo do clube dizem Pyongyang, onde ele joga: fica Pyongyang;
  - Pyongyang City = Pyongyang Club (o título de 1991; a RSSSF: "Pyongyang City Sports Group [includes Pyongyang
    Club]") = Pyongyang Municipal (2007) = Pyongyang SC (de 2017/18 em diante); o artigo "Pyongyang Sports Club" é o
    mesmo de "Pyongyang City Sports Club" (redirecionamento), fundado em 30/04/1956; em 1971 absorveu o Rodongja e o
    Morambong (RSSSF, nkorfound: "merged with Pyongyang City SG"), ficando com o nome e a história dele;
  - Kyonggongopsong = Kyonggongop = Ministry of Light Industry (o time do Ministério da Indústria Leve; o artigo: "Ministry
    of Light Industry Sports Club"; a RSSSF de 2017/18: "Kyonggongopson (Ministry of Lighty Industry Team)");
  - Kigwancha = Locomotive (o time da ferrovia, de Sinuiju; o artigo: "known as the Sinuiju Locomotive Sports Club");
  - Amnokgang = Amrokgang = Amrokkang (o time da polícia, Ministério da Segurança Social; o artigo diz Pyongyang; a
    RSSSF da fundação diz Sinuiju, de onde ele veio): fica Pyongyang;
  - Chadongcha = Jadongcha (1995) = Chandongcha, o campeão de 1989 (a lista da RSSSF: "Chandongcha (Ch'ŏngjin)"; o
    artigo da liga: "Ch'andongja", que jogou a Copa dos Campeões da Ásia de 1989/90). O artigo "Chadongcha Sports Club"
    (자동차체육단, "Also spelled Jadongcha") põe o clube em Chongjin, com o campo "Chandongja Park": mesmo nome em coreano
    (자동차, "automóvel") e mesma cidade. Confirmado em 24/12/2026: a RSSSF da Copa dos Campeões da Ásia de 1989/90
    (tablesa/ascup90.html, o grupo 6 em Shenyang) dá o time norte-coreano como "Chadongcha (Jandongcha, N.Kor.)", e o
    artigo da Wikipédia em inglês da mesma copa liga esse time ao artigo do Chadongcha Sports Club (data/cache/ident-prk-1/);
- clubes à parte, sem ligação com outros (os artigos dizem que cada um tem o seu ministério ou a sua organização):
  Sobaeksu e Ryomyong (do Exército, como o April 25, mas o artigo do April 25 e a RSSSF os tratam como clubes
  separados), Jebi (da Força Aérea), Rimyongsu (Sariwon, polícia), Hwaebul (Pochon, fundado em 2013, da Liga da
  Juventude), Sonbong (Rason, Guarda Vermelha Operária-Camponesa), Wolmido (Kimchaek, Ministério da Cultura),
  Kalmaegi, Mangyongbong, Myohyangsan, Ryongnamsan (da Universidade Kim Il Sung), Ponghwasan, Maebong, Wangjaesan,
  Taeryonggang, Hwangryongsan e a "Sports University" de 1995 (sem artigo; não é a North Hwanghae Provincial College
  of Physical Education, que a RSSSF lista à parte em 2002 e 2007).
- O "[aka Saio]" das tabelas da RSSSF de 2017/18 é o April 25 ("Sa io" é 4.25 em coreano); na tabela final a nota
  caiu na linha do Ryomyong, por engano.
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, província, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "Amnokgang": ("Pyongyang", "Pyongyang", "PRK"),
    "April 25": ("Pyongyang", "Pyongyang", "PRK"),
    "Chadongcha": ("Chongjin", "Hamgyong do Norte", "PRK"),
    "Hwaebul": ("Pochon", "Ryanggang", "PRK"),
    "Hwangryongsan": ("", "", "PRK"),
    "Chobyong": ("", "", "PRK"),
    "Jebi": ("Pyongyang", "Pyongyang", "PRK"),
    "Kalmaegi": ("", "", "PRK"),
    "Kigwancha": ("Sinuiju", "Pyongan do Norte", "PRK"),
    "Kyonggongopsong": ("Pyongyang", "Pyongyang", "PRK"),
    "Maebong": ("", "", "PRK"),
    "Mangyongbong": ("Pyongyang", "Pyongyang", "PRK"),
    "Myohyangsan": ("", "", "PRK"),
    "Ponghwasan": ("", "", "PRK"),
    "Paekkumsan": ("Tanchon", "Hamgyong do Sul", "PRK"),
    "Pyongyang City": ("Pyongyang", "Pyongyang", "PRK"),
    "Rimyongsu": ("Sariwon", "Hwanghae do Norte", "PRK"),
    "Ryomyong": ("Pyongyang", "Pyongyang", "PRK"),
    "Ryongaksan": ("", "", "PRK"),
    "Ryongnamsan": ("Pyongyang", "Pyongyang", "PRK"),
    "Sobaeksu": ("Pyongyang", "Pyongyang", "PRK"),
    "Sonbong": ("Rason", "Rason", "PRK"),
    "Sports University": ("", "", "PRK"),
    "Taeryonggang": ("", "", "PRK"),
    "Wangjaesan": ("", "", "PRK"),
    "Wolmido": ("Kimchaek", "Hamgyong do Norte", "PRK"),
}

# chave normalizada (sem acento, minúscula, sem apóstrofo, sem a cidade entre parênteses, sem "sports club" e afins)
REGRAS: list[tuple[str, str]] = [
    (r"^(april 25|25 april|24 april|4 ?25)$", "April 25"),
    (r"^am(nok|rok)[kg]?ang$", "Amnokgang"),
    (r"^(kigwan(ch|x?ch)a|locomotive)$", "Kigwancha"),
    (r"^pyongyang( city| club| municipal| csg)?$", "Pyongyang City"),
    (r"^rimyon(g)?su$", "Rimyongsu"),
    (r"^ryomyong$", "Ryomyong"),
    (r"^sobaeksu$", "Sobaeksu"),
    (r"^hwae?(b|p+)ul$", "Hwaebul"),
    (r"^sonbong$", "Sonbong"),
    (r"^wolmido$", "Wolmido"),
    (r"^(kyonggongop(song?)?|(m |ministry (of )?)?light+y? industry)$", "Kyonggongopsong"),
    (r"^(jebi|chebi)$", "Jebi"),
    (r"^kalmaegi$", "Kalmaegi"),
    (r"^mangyong?bong$", "Mangyongbong"),
    (r"^myohyangsan$", "Myohyangsan"),
    (r"^ryongnamsan$", "Ryongnamsan"),
    (r"^ponghwasan$", "Ponghwasan"),
    (r"^maebong$", "Maebong"),
    (r"^wangjaesan$", "Wangjaesan"),
    (r"^taeryonggang$", "Taeryonggang"),
    (r"^hwangryongsan$", "Hwangryongsan"),
    (r"^(chadongcha|jadongcha|chandongcha|chandongja)$", "Chadongcha"),
    (r"^sports u(niversity)?$", "Sports University"),
    (r"^ryong ?aksan$", "Ryongaksan"),
    (r"^chobyong$", "Chobyong"),
    (r"^paekkumsan$", "Paekkumsan"),
]


def chave(nome: str) -> str:
    s = re.sub(r"['´`’]", "", nome)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\s*\([^)]*\)$", "", s)                         # "April 25 (Pyongyang)": a cidade
    s = re.sub(r"[\-/.,]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\b(sports club|sports group|sports team|sport group|s g|sg|sc|fc)$", "", s).strip()
    return re.sub(r"\s+", " ", s)


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` (a temporada não muda nada nesta liga)."""
    k = chave(nome)
    for rx, c in REGRAS:
        if re.search(rx, k):
            return c
    return None


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for n in sys.argv[1:]:
        print(n, "->", chave(n), "->", clube(n))
