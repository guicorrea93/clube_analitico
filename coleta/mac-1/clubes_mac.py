"""Identidade dos clubes da liga de Macau: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o nome do clube sem o patrocinador, o último que ele usou na 1ª divisão, curto como a RSSSF e o ogol
dão. Os nomes portugueses que já existem no banco levam "de Macau": Benfica de Macau (a "Casa do Sport Lisboa e
Benfica", o Benfica é de Portugal), Sporting de Macau (o "Sporting Clube de Macau", o Sporting é de Portugal) e FC Porto
de Macau (a "Casa do Futebol Clube do Porto"). Os outros nomes não existem no banco nem nos pacotes das outras ligas
(conferido em 23/12/2026).

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelas
notas das páginas da RSSSF, pela lista de campeões da RSSSF ("Number of Titles"), pelos artigos dos clubes na Wikipédia
em inglês (data/coleta/mac-1/wikipedia/clubes/, consulta de 23/12/2026) e pelos números das tabelas (RSSSF x jogos x
Wikipédia):
- troca de nome, o mesmo clube:
  - Must IPO = Chao Pak Kei (2013 a 2024; "CPK", "MUST CPK"): a RSSSF de 2025 ("(Must) Chao Pak Kei changed name to Must
    IPO") e a lista de campeões ("Must IPO [includes Chao Pak Kei]", 5 títulos); o artigo ("established as Chao Pak Kei
    FC ... in 2008"); o nome de exibição é o atual;
  - Ka I = Windsor Arch Ka I (2009 a 2015; "W.A. Ka I") = Tak Chun Ka I (2016 a 2018): a RSSSF ("promoted club Ka I were
    renamed Windsor Arch Ka I", 2009; "Windsor Arch Ka I were renamed Tak Chun Ka I", 2016), a lista de campeões ("Ka I
    (temporarily called Windsor Arch Ka I and Tak Chun Ka I)") e o artigo ("As of 2018 season the club became known again
    as Ka I");
  - Serviços de Alfândega = Polícia Marítima e Fiscal (1999/00 e 2000/01; "P.M. Fiscal", "Polícia MF"): a RSSSF de
    2001/02 ("Polícia Marítima e Fiscal changed name to CD dos Serviços de Alfândega"; a polícia marítima virou os
    Serviços de Alfândega em 2001); "Serviços" e "Alfândega" nas rodadas;
  - Artilheiros = Pau Peng (a RSSSF: "club also known as Pau Peng", 2009 a 2011) = Grupo Desportivo Artilheiros (2026):
    o artigo ("formed in 1982 in the Taipa area ... two first division titles ... 1994/95 and 1995/96"), o mesmo nome e
    a mesma cidade;
  - Polícia de Segurança Pública = Polícia (1999/00, 2005) = Polícia SP = GD da Polícia de Segurança Pública = PSP Macau
    (ogol): a RSSSF ("full name: Polícia de Segurança Pública (their first title since 1973)", 1999/00) e o artigo
    ("Macau Championship: 4 ... 1949, 1973, 2000, 2005");
  - Benfica de Macau = Casa do Sport Lisboa e Benfica (em Macau) = Benfica (2012 em diante): o artigo ("founded on 17
    October 1951, as the House No. 232 of S.L. Benfica"); o "Sport Macau e Benfica" dos anos 1950 fica fora do escopo;
  - FC Porto de Macau = FC Porto (2010) = Casa do Futebol Clube do Porto (2011, 2012) = Casa do FC Porto (ogol): o artigo
    (fundado em 2006, "Casa do Futebol Clube do Porto de Macao");
  - Monte Carlo = M Carlo = (Clube) Grupo Desportivo Monte Carlo (fundado em 1984, o artigo);
  - Autoridade Monetária = Autoridade Monetária e Cambial = Autoridade (M) (o clube da AMCM, o banco central de Macau);
  - Vong Chiu = Dynasty/Vong Chiu (o ogol, 2007/08 e 2009);
  - Ching Fung = Cheng Fung (Fong) FC (a Wikipédia); Chiba = Macau Chiba (o ogol e o artigo: "previously also been
    named Chiba Sport and Ivo Chiba"); G. Universe = Gorilla of the Universe (o ogol e o artigo); Universidade de Macau
    = University of Macau; Gala = Gala FC; Lai Chi = Lai Chi (football); Hoi Fan = Clube de Natação Hoi Fan; CFB Macau =
    C.F.B. Macau; Toi Seng = Toi San (o ogol de 2023, os mesmos jogos); Vá Luen = Va Luen.
- seleções de base, um clube só (MFA Development): Macao U-18 (2006), Macao U-19 (2007), Macao U-21 (2007/08), Macao
  U-23 (2009 a 2011) e MFA Development (Team) (2012 a 2019; "Macau S23" no ogol de 2019). Do agente: é o time da
  federação (Macau Football Association Development, o artigo: "run by the Macau Football Association and only fields
  under-23 players", criado em 2005), na mesma vaga da 1ª divisão desde 2006 ("Macao U-18 team to enter first division up
  to 2009 when the team is to take part in the 5th East Asian Games", a RSSSF de 2006; "Macao U-23 [*1] aka MFA
  Development Team", a de 2011); a geração subiu de categoria a cada ano (sub-18, sub-19, sub-21, sub-23), e o ogol dá um
  time só ("MFA Development", de 2007/08 a 2017). Confirmado em 24/12/2026 pela Wikipédia em chinês (澳門發展隊, "由澳門足球
  總會建立", criado pela federação): a tabela de temporadas do clube começa em 2008 com os números do Macao U-21 da RSSSF
  de 2007/08 (7º, 14 jogos, 4-1-9, 20-35, 13 pontos) e segue com o Macao U-23 de 2009 (3º, 24 pontos) e de 2010 e 2011;
  2006 e 2007 ficam pela nota da RSSSF de 2006 (o mesmo time até os Jogos da Ásia Oriental de 2009).
- os campeões de 1984/85 a 1998/99 que não jogam de 1999/00 em diante (Wa Seng, Hap Kuan, Negro Rubro) entram só com o
  nome da lista; o Leng Ngan, campeão de 1992/93, é o mesmo Leng Ngan da 1ª divisão de 2000/01 (o mesmo nome; a RSSSF
  de 1999/00 o dá promovido da 2ª divisão). Confirmado em 24/12/2026 pela Wikipédia em chinês (凌雁足球會): o clube de
  Macau que existe hoje (na liga de reservas de 2023) é o que "曾在1993年奪得甲組聯賽的冠軍頭銜" (foi campeão em 1993).

País: todos MAC (o código da FIFA).
"""
from __future__ import annotations

import re
import unicodedata

MACAU = ("Macau", "", "MAC")
TAIPA = ("Taipa", "", "MAC")
# nome de exibição -> (cidade, região, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "Artilheiros": TAIPA,
    "Autoridade Monetária": MACAU,
    "Barra": MACAU,
    "Benfica de Macau": MACAU,
    "Bombeiros": MACAU,
    "CFB Macau": MACAU,
    "Casa de Portugal": MACAU,
    "Chiba": MACAU,
    "Ching Fung": MACAU,
    "Chuac Lun": MACAU,
    "FC Porto de Macau": MACAU,
    "G. Universe": MACAU,
    "Gala": MACAU,
    "Hang Sai": MACAU,
    "Hap Kuan": MACAU,
    "Heng Tai": MACAU,
    "Hoi Fan": MACAU,
    "Hong Lok": MACAU,
    "Hong Ngai": MACAU,
    "Ip U": MACAU,
    "Ka I": TAIPA,
    "Kei Lun": MACAU,
    "Keong Sai": MACAU,
    "Kin Chong": MACAU,
    "Kuan Tai": MACAU,
    "Lai Chi": MACAU,
    "Lam Ieng": MACAU,
    "Lam Pak": MACAU,
    "Leng Ngan": MACAU,
    "Lun Lok": MACAU,
    "MFA Development": MACAU,
    "Monte Carlo": MACAU,
    "Must IPO": TAIPA,
    "Negro Rubro": MACAU,
    "Polícia de Segurança Pública": MACAU,
    "Serviços de Alfândega": MACAU,
    "Shao Jiang": MACAU,
    "Sporting de Macau": MACAU,
    "Tim Iec": MACAU,
    "Toi Seng": MACAU,
    "Universidade de Macau": MACAU,
    "Vong Chiu": MACAU,
    "Vá Luen": MACAU,
    "Wa Seng": MACAU,
}
PAISES = {"MAC": ("Macau", "AFC")}

# chave normalizada (sem acento, minúscula; ., -, /, , e ' viram espaço; sem o "GD", "CD", "FC", "SC", "AD" e "Grupo
# Desportivo"/"Clube Desportivo" do começo ou do fim; sem o "(football)" da Wikipédia) -> clube
REGRAS: list[tuple[str, str]] = [
    (r"^(artilheiros|pau peng)$", "Artilheiros"),
    (r"^(autoridade( m| monetaria( e cambial)?)?|amcm)$", "Autoridade Monetária"),
    (r"^barra$", "Barra"),
    (r"^((casa do )?(sport lisboa e )?benfica( de macau| em macau)?|s l benfica de macau)$", "Benfica de Macau"),
    (r"^bombeiros$", "Bombeiros"),
    (r"^c ?f ?b macau$", "CFB Macau"),
    (r"^casa de portugal( em macau)?$", "Casa de Portugal"),
    (r"^(macau )?chiba$", "Chiba"),
    (r"^ch?eng fung$|^ching fung$", "Ching Fung"),
    (r"^chuac lun$", "Chuac Lun"),
    (r"^((casa do )?(futebol clube do |fc )?porto( de macau)?)$", "FC Porto de Macau"),
    (r"^(g universe|gorilla of the universe)$", "G. Universe"),
    (r"^gala$", "Gala"),
    (r"^hang sai$", "Hang Sai"),
    (r"^hap kuan$", "Hap Kuan"),
    (r"^heng tai$", "Heng Tai"),
    (r"^(clube de natacao )?hoi fan$", "Hoi Fan"),
    (r"^hong lok$", "Hong Lok"),
    (r"^hong ngai$", "Hong Ngai"),
    (r"^ip u$", "Ip U"),
    (r"^((windsor arch|w a|tak chun) )?ka i$", "Ka I"),
    (r"^kei lun$", "Kei Lun"),
    (r"^keong sai$", "Keong Sai"),
    (r"^kin chong$", "Kin Chong"),
    (r"^kuan tai$", "Kuan Tai"),
    (r"^lai chi$", "Lai Chi"),
    (r"^lam ieng$", "Lam Ieng"),
    (r"^lam pak$", "Lam Pak"),
    (r"^leng ngan$", "Leng Ngan"),
    (r"^lun lok$", "Lun Lok"),
    (r"^(macao u 1[89]|macao u 2[13]|macau s23|mfa develop(ment)?( team)?|development)$", "MFA Development"),
    (r"^(m carlo|monte carlo)$", "Monte Carlo"),
    (r"^(must ipo|(must )?chao pak kei|c ?p ?k|must cpk)$", "Must IPO"),
    (r"^negro rubro$", "Negro Rubro"),
    (r"^(policia( sp| de seguranca publica)?|psp macau|da policia de seguranca publica)$", "Polícia de Segurança Pública"),
    (r"^(p m fiscal|policia (maritima e fiscal|mf)|(dos )?servicos( de alfandega)?|alfandega)$", "Serviços de Alfândega"),
    (r"^shao jiang( sa)?$", "Shao Jiang"),
    (r"^sporting( clube)?( de macau)?$", "Sporting de Macau"),
    (r"^tim iec$", "Tim Iec"),
    (r"^toi (seng|san)$", "Toi Seng"),
    (r"^(universidade( de macau)?|university of macau)$", "Universidade de Macau"),
    (r"^((dynasty )?vong chiu)$", "Vong Chiu"),
    (r"^va luen$", "Vá Luen"),
    (r"^wa seng$", "Wa Seng"),
]


def chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\((football|macau)\)", " ", s)
    s = re.sub(r"[.\-/,']", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"^(grupo desportivo|clube desportivo|gd|g d|cd|c d|ad|a d|fc|f c)\s+", "", s)
    s = re.sub(r"\s+(fc|f c|sc|s c|sa)$", "", s)
    return s


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` (a temporada `tp` não muda nada em Macau: fica para o padrão das outras
    ligas)."""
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
