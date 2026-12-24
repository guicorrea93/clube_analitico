"""Identidade dos clubes da liga do Kuwait: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o nome do clube na grafia da Wikipédia em inglês, sem "SC"/"FC", com o "Al-" com hífen; com a cidade
quando o nome árabe é comum e já é (ou pode ser) de um clube de outro país (regra dos nomes árabes do COMECE-AQUI da
comum-asia, seção 5, como na Jordânia): Al-Arabi de Kuwait City (há o de Doha, o de Irbid e o de Unaizah), Al-Qadsia de
Kuwait City (há o Al-Qadsiah de Khobar e o Al-Qadisiyah de Bani Walid), Al-Nasr de Jleeb Al-Shuyoukh (há os de Dubai,
Amman, Benghazi e do Cairo; a RSSSF dá a cidade "Jleeb al-Shyookh"), Al-Shabab de Ahmadi (há o da Arábia Saudita e os de
Dubai, Amman e Baghdad), Al-Yarmouk de Mishref (há o da Líbia e o de Amman), Al-Shorta de Kuwait City (há o do Iraque),
Al-Tadamon de Farwaniya e Al-Sahel de Abu Halifa (nomes comuns na região). Os nomes de lugar ficam puros: Al-Kuwait
(Kaifan), Kazma, Al-Salmiya, Al-Fahaheel, Khaitan, Al-Sulaibikhat, Al-Jahra, Burgan.

As grafias variam muito entre as páginas da RSSSF (Al-Qadisiya, Al-Qadissiyah, Qadeseya, Qadisiyyah; Salmiya, Salemeya,
Salimiya; Fehayheel, Fehaihil, Fehaiheel; Solaybeekhat, Selaibekhat, Sulabkhat; Khitan, Kheetan; Yarmouk, Yarmook,
Yarmuk; Tadamon, Tadamun, Tadhamon) e no ogol ("Qadsia SC", "Kuwait SC", "Al-Fahaheel", "Khaitan SC"): a chave tira os
acentos, o "Al-", o "SC"/"FC"/"Club", a cidade entre parênteses e, nos nomes da Wikipédia, o "Kuwait" do fim ("Al
Qadisiya Kuwait", "Al Kazma Kuwait").

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/kuw-1/wikipedia/clubes/, consulta de 23/12/2026), pelas tabelas
dos artigos das temporadas (o artigo ligado a cada linha, casado com a tabela da RSSSF pelos números) e pela lista de
campeões da RSSSF (rsssf/kuwchamp.html):
- troca de nome, o mesmo clube: Al-Arabi = Al-Uruba (1953; "On 20 October 1960, the name was changed to Al-Arabi");
  Al-Qadsia = Al-Jazira (1953; o mesmo dia de 1960); Al-Jahra = Al-Shuhada (1966; Al-Jahra desde 1972, antes da 1ª
  divisão); o Al-Kuwait é o "Kuwait SC" de Kaifan ("Al Kuwait Kaifan" na Wikipédia), fundado em 1960;
- o Al-Tadamon "went bankrupt" (RSSSF 2015/16: a liga teve 13 clubes, sem ele; Wikipédia: "bankruptcy, did not
  compete") e voltou em 2016/17 marcado "[N]"
  (novo na 1ª divisão, como o Burgan): nenhuma fonte fala em refundação nem em clube novo (a Wikipédia dá a fundação de
  1965 e a mesma sede, Farwaniya): o mesmo clube. Confirmado em 24/12/2026: na mesma temporada de 2015/16 o
  Al-Tadamon jogou a Copa da Federação (grupo B, 6 jogos) e a Copa do Emir (Tadamon 0-1 Burgan, 21/10/2015) na
  página da RSSSF (kuw2016.html): o clube seguiu existindo, só saiu da liga; o artigo ar ("نادي التضامن
  (الكويت)") dá a fundação de 1965, o registro nº 37 e o estatuto renovado em 1995, sem refundação;
- o Al-Shabab de 1964/65 e 1965/66 (rebaixado em 1965/66, de volta em 1974/75) é o de Ahmadi (fundado em 1963; o artigo
  da temporada 1964/65 liga a linha dele ao "Al-Shabab SC (Al Ahmadi)"; a RSSSF dá a cidade "[Ahmadi]" de 1999/2000 em
  diante e o nome não muda): o mesmo clube;
- separados: os times de escola, de faculdade e da polícia das três primeiras temporadas (1961/62 a 1963/64; a lista de
  campeões da RSSSF: "Originally the league included teams from high schools, university or the police force; since
  1963/64 only 'proper' sports or football clubs were represented"): Thanwit Al-Shoike (o colégio de Shuwaikh), Thanwit
  Kifan (o colégio de Kaifan), Al-Kalia Al-Saneia (a faculdade industrial) e Al-Shorta de Kuwait City (a polícia), cada
  um um clube à parte, sem ligação com os clubes de hoje; o Burgan (fundado em 2007) é um clube novo, sem ligação com
  outro.
As regras foram conferidas casando, temporada a temporada, a tabela da RSSSF com a da Wikipédia (o artigo de cada linha)
pelos números: as duas batem clube a clube em todas as temporadas com as duas tabelas, menos as poucas diferenças de gols
do relatório (docs/coleta/kuw-1.md), sempre no mesmo clube; e os jogos de cada temporada fecham a tabela da RSSSF com os
nomes dados por estas regras.
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, província, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "Al-Arabi de Kuwait City": ("Kuwait City", "Capital", "KUW"),
    "Al-Kuwait": ("Kaifan", "Capital", "KUW"),
    "Al-Qadsia de Kuwait City": ("Kuwait City", "Hawalli", "KUW"),
    "Kazma": ("Kuwait City", "Capital", "KUW"),
    "Al-Salmiya": ("Salmiya", "Hawalli", "KUW"),
    "Al-Fahaheel": ("Fahaheel", "Ahmadi", "KUW"),
    "Al-Yarmouk de Mishref": ("Mishref", "Mubarak Al-Kabeer", "KUW"),
    "Al-Tadamon de Farwaniya": ("Farwaniya", "Farwaniya", "KUW"),
    "Al-Shabab de Ahmadi": ("Ahmadi", "Ahmadi", "KUW"),
    "Khaitan": ("Khaitan", "Farwaniya", "KUW"),
    "Al-Nasr de Jleeb Al-Shuyoukh": ("Jleeb Al-Shuyoukh", "Farwaniya", "KUW"),
    "Al-Sahel de Abu Halifa": ("Abu Halifa", "Ahmadi", "KUW"),
    "Al-Sulaibikhat": ("Sulaibikhat", "Capital", "KUW"),
    "Al-Jahra": ("Jahra", "Jahra", "KUW"),
    "Burgan": ("Kuwait City", "Capital", "KUW"),
    "Thanwit Al-Shoike": ("Shuwaikh", "Capital", "KUW"),
    "Thanwit Kifan": ("Kaifan", "Capital", "KUW"),
    "Al-Kalia Al-Saneia": ("Kuwait City", "Capital", "KUW"),
    "Al-Shorta de Kuwait City": ("Kuwait City", "Capital", "KUW"),
}

# chave normalizada (sem acento, minúscula, sem o "al", sem o "sc"/"fc"/"club", sem a cidade entre parênteses; ', ´,
# -, . e / viram espaço)
REGRAS: list[tuple[str, str]] = [
    (r"^arabi$", "Al-Arabi de Kuwait City"),
    (r"^(kuwait|kuwait kaifan)$", "Al-Kuwait"),
    (r"^(qadisiya|qadissiyah|qadissiyyah|qadisiyyah|qadisiyah|qadeseya|qadsia|qadsiya)$", "Al-Qadsia de Kuwait City"),
    (r"^(kazma|qazma)$", "Kazma"),
    (r"^(salmiya|salmiyah|salemeya|salimiya|salimiyah)$", "Al-Salmiya"),
    (r"^(fehayheel|fehaihil|fehaiheel|fahaheel|fheyheel|fehaihel)$", "Al-Fahaheel"),
    (r"^(yarmouk|yarmook|yarmuk)$", "Al-Yarmouk de Mishref"),
    (r"^(tadamon|tadamun|tadhamon|tadmaon)$", "Al-Tadamon de Farwaniya"),
    (r"^shabab( ahmadi)?$", "Al-Shabab de Ahmadi"),
    (r"^(khitan|kheetan|khaitan)$", "Khaitan"),
    (r"^(nasr|naser|nasar)$", "Al-Nasr de Jleeb Al-Shuyoukh"),
    (r"^(sahel|sahil)$", "Al-Sahel de Abu Halifa"),
    (r"^(solaybeekhat|selaybeekhat|selaibekhat|selaibikhat|salibkhaet|sulabkhat|sulaibikhat|salibikhaet|solaybkeehat)$", "Al-Sulaibikhat"),
    (r"^jahraa?$", "Al-Jahra"),
    (r"^burgan$", "Burgan"),
    (r"^thanwi[rt] al shoike$", "Thanwit Al-Shoike"),
    (r"^thanwit kifan$", "Thanwit Kifan"),
    (r"^kalia al saneia$", "Al-Kalia Al-Saneia"),
    (r"^shorta$", "Al-Shorta de Kuwait City"),
]


def chave(nome: str) -> str:
    s = re.sub(r"['´`*]", "", nome).strip()                   # "Al Salmiya *" (Wikipédia, 1999/2000)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\s*\([^)]*\)$", "", s)                         # "Al-Arabi SC (Kuwait)": a cidade ou o país
    s = re.sub(r"[\-/.,]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\s+(sporting club|sports club|sc|fc|club)$", "", s).strip()
    s = re.sub(r"^al\b\s*", "", s).strip()                      # "Al-Qadisiya", "al-Sahil"
    s = re.sub(r"(?<=\w) kuwait$", "", s) if s not in ("kuwait",) else s   # "Al Qadisiya Kuwait" (Wikipédia)
    return re.sub(r"\s+", " ", s)


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp`."""
    k = chave(nome)
    for rx, c in REGRAS:
        if re.search(rx, k):
            return c
    return None
