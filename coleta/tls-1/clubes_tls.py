"""Identidade dos clubes da Primeira Divisão de Timor-Leste (tls-1): cada grafia de cada fonte (RSSSF, ogol, Wikipédia,
lista de campeões) aponta para um clube.

Nome de exibição: o nome curto que o clube usa hoje (ou o último que usou na liga), sem o "FC"/"CF"/"AS" e sem
patrocinador ("Karketu Dili FC" -> Karketu Dili; "Atlético Ultramar/Coração FC" -> Coração). Exceções, com o motivo:
- Benfica Laulara: o nome oficial é "Associação Desportiva e Sport Laulara e Benfica"; "Benfica" já é de clubes de
  Portugal, de Angola, da Jamaica e de São Cristóvão no banco. Fica o nome curto da RSSSF e da Wikipédia ("Benfica
  Laulara"), que já leva o lugar (Laulara, município de Aileu) e separa do Sport Dili e Benfica ("Benfica Dili", da 2ª
  divisão, que nunca jogou a 1ª);
- Académica de Dili: "Académica" já é o de Coimbra (Portugal) no banco; leva a cidade, como "Académica do Lobito";
- Boavista Timor-Leste: "Boavista" já é o do Porto (Portugal) no banco; fica o nome do clube ("Boavista Futebol Clube
  Timor Leste", "Boavista Timor" na RSSSF);
- Santa Cruz de Dili: "Santa Cruz" já é o de Recife no banco (e há dezenas de outros); leva a cidade, como o título do
  artigo da Wikipédia ("Santa Cruz Futebol Clube Dili") e a RSSSF ("Santa Cruz FC (Dili)");
- Zebra Baucau: o nome que a Wikipédia ("Clube Futebol Zebra Baucau, also known as Zebra Baucau") e o ogol usam;
- AS Marca: "Marca" sozinho é ambíguo; fica o nome da Wikipédia de 2026 ("AS Marca").

Identidade (regra D-29 a: (1) troca de nome na mesma cidade = mesmo clube; (2) compra ou transferência da vaga e
refundação = outro clube; (3) a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelas
notas da RSSSF, pelos artigos dos clubes na Wikipédia em inglês (data/coleta/tls-1/wikipedia/clubes/, consulta de
23/12/2026) e casando a tabela da RSSSF com os jogos e com a tabela da Wikipédia pelos números:
- Boavista Timor-Leste = Carsae FC (2016 e 2017): a RSSSF de 2018 ("[*] Carsae FC were renamed Boavista FC
  Timor-Leste") e o artigo ("In 2018, the club changed it name to Boavista Futebol Clube Timor Leste"; o artigo "Carsae
  FC" redireciona para o do Boavista). O ogol já chama o clube de "Boavista Timor Leste" em 2016 (o nome atual dele) e
  de "Carsae FC" em 2017 e 2018. A Wikipédia põe o "Boavista TL" em 3º em 2017, o lugar do Carsae na RSSSF. Regra 1. O
  clube desistiu antes da temporada de 2021 (RSSSF: "withdrew") e não voltou;
- Coração = Atlético Ultramar (Manatuto, 2018, 2019) = Atlético Ultramar/Coração (2023): a RSSSF ("Atlético Ultramar
  were renamed Atlético Ultramar/Coração FC", 2023; "Atlético Ultramar/Coração FC were renamed Coração FC", 2025) e o
  artigo ("Coração Football Club, formerly known as Atlético Ultramar ... based in Manatuto"). Regra 1;
- Benfica Laulara = AD Sport Laulara e Benfica = SLB Laulara; o Sport Dili e Benfica ("Benfica Dili") é outro clube
  (artigos separados; os dois jogaram a Faze Apuramentu de 2015/16, em grupos diferentes, o A e o D); nas fontes da 1ª divisão, "Benfica" sozinho é sempre o de Laulara (2019: a matriz da Wikipédia; 2023: a nota da
  RSSSF sobre o W.O.);
- Porto Taibesse = "Porto Taibessi" = "Porto Taibesi" (grafias da Wikipédia; o artigo "FC Porto Taibesi" é o mesmo do
  "FC Porto Taibesse");
- Académica de Dili = CF Académica = AS Académica ("Académica e Sporting de Timor", o nome completo do artigo); o
  Sporting Clube de Timor, da 2ª divisão, é outro clube (artigo próprio, fundado em 1938);
- DIT = Dili Institute of Technology FC (RSSSF: "[*] DIT = Dili Institute of Technology");
- Assalam = Assalam FC (Nafatin) = Assalam Sport Club (o artigo: "based in Dili");
- Lalenok United = Lalenok United FC (Dili): desistiu antes da temporada de 2023 (RSSSF: "withdrew") e voltou depois à
  2ª divisão (fora do escopo).

País: todos TLS (o país é novo no banco: Timor-Leste, AFC).
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, região, país); a região é o município
CLUBES: dict[str, tuple[str, str, str]] = {
    "Académica de Dili": ("Dili", "Dili", "TLS"),
    "Aitana": ("Dili", "Dili", "TLS"),
    "AS Marca": ("Dili", "Dili", "TLS"),
    "Assalam": ("Dili", "Dili", "TLS"),
    "Benfica Laulara": ("Laulara", "Aileu", "TLS"),
    "Boavista Timor-Leste": ("Dili", "Dili", "TLS"),
    "Cacusan": ("Dili", "Dili", "TLS"),
    "Coração": ("Manatuto", "Manatuto", "TLS"),
    "DIT": ("Dili", "Dili", "TLS"),
    "Emmanuel": ("Dili", "Dili", "TLS"),
    "Karketu Dili": ("Dili", "Dili", "TLS"),
    "Lalenok United": ("Dili", "Dili", "TLS"),
    "Ponta Leste": ("Dili", "Dili", "TLS"),
    "Porto Taibesse": ("Dili", "Dili", "TLS"),
    "Santa Cruz de Dili": ("Dili", "Dili", "TLS"),
    "Zebra Baucau": ("Baucau", "Baucau", "TLS"),
}
PAISES = {"TLS": ("Timor-Leste", "AFC")}

# chave normalizada (sem acento, minúscula, sem o "FC"/"CF"/"F.C."; ., -, –, /, , e ' viram espaço) -> clube
REGRAS: list[tuple[str, str]] = [
    (r"^(as |cf )?academica( e sporting de timor)?( de dili)?$", "Académica de Dili"),
    (r"^aitana$", "Aitana"),
    (r"^(as )?marca$", "AS Marca"),
    (r"^assalam( sc| sport club)?$", "Assalam"),
    (r"^(ad |associacao desportiva e )?(sport laulara e benfica|benfica laulara|slb laulara)$|^benfica$",
     "Benfica Laulara"),
    (r"^(carsae|boavista( futebol clube)?( timor( leste)?| tl)?)$", "Boavista Timor-Leste"),
    (r"^cacusan( clube do futebol)?$", "Cacusan"),
    (r"^((atletico )?ultramar( coracao)?|coracao( football club)?)$", "Coração"),
    (r"^(dit|d i t|dili institute of technology)$", "DIT"),
    (r"^emmanuel( futebol clube)?$", "Emmanuel"),
    (r"^karketu( dili)?( futebol clube)?$", "Karketu Dili"),
    (r"^lalenok( united)?( football club)?$", "Lalenok United"),
    (r"^(as )?ponta leste$", "Ponta Leste"),
    (r"^porto( taibesse| taibessi| taibesi)?$", "Porto Taibesse"),
    (r"^santa cruz( futebol clube)?( dili)?$", "Santa Cruz de Dili"),
    (r"^(clube futebol )?zebra( baucau)?$", "Zebra Baucau"),
]


def chave(nome: str) -> str:
    s = re.sub(r"[–—‐]", "-", nome)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\(.*?\)", " ", s)   # a cidade entre parênteses da RSSSF ("Zebra CF (Baucau)")
    s = re.sub(r"[.\-/,'–]", " ", s)
    s = re.sub(r"\b(fc|cf|f c|c f)\b", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp` (nenhuma regra depende da temporada)."""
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
