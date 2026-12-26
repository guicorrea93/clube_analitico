"""Identidade dos clubes de Cabo Verde: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("CS Mindelense", "Sporting da Praia", "Académico
  do Aeroporto").
- A RSSSF põe a ilha entre colchetes depois do nome ("Académica [Sal]", "CS Mindelense [São Vicente]"); o ler_rsssf a
  troca por parênteses e as regras usam a ilha: há uma Académica em quase toda ilha.
- As Académicas (decisão 7 do escopo, opção A: quatro clubes distintos, como a RSSSF, a federação e a Wikipédia pt):
  Académica Operária (Sal-Rei, Boa Vista; "Académica (Sal-Rei) [Boa Vista]", campeã de 1983; "Associação Académica e
  Operária da Boa Vista", "Académica da Boa Vista") é outro clube que o Sal-Rei FC (Sport Sal-Rei Clube, campeão de
  2004); a Académica do Sal (Espargos; "Académica (Espargos) [Sal]", campeã de 1993, "Associação Académica do Sal") é
  outro clube que o Académico do Aeroporto (Espargos; "Académico do Sal", "Académico [Sal]", campeão de 2003). E mais:
  Académica do Mindelo, da Praia, do Fogo (São Filipe), da Brava, da Calheta (Maio) e do Porto Novo (Santo Antão Sul; a
  "Académica [Santo Antão]" de 1997, antes da divisão da ilha em duas zonas, é ela, a única Académica de Santo Antão no
  campeonato).
- Os que mudaram de nome ou têm nome longo são um só: Desportivo da Praia = Grupo Desportivo e Cultural da Praia (1990;
  "Champions Santiago Sul: Grupo Desportivo e Cultural da Praia", 2016, que joga como "Desportivo da Praia"); Desportivo
  Ribeira Brava = CD Ribeira Brava = GD Ribeira Brava (São Nicolau); Os Sanjoanenses (Ribeira das Patas, Porto Novo) =
  "Sanjoanense [Santo Antão]" (2002); Vulcânico do Fogo = Vulcânicos (São Filipe); Juventude do Sal = "Juventude" (1976,
  campeão do Sal) = "FC Juventude" (2012, "champions Sal"); Juventude do Norte = Juventude Clube do Norte (João Galego,
  Boa Vista).
- Confirmadas na pesquisa de pendências de fonte (25/12/2026): a "Académica [Santo Antão]" de 1997 = Académica do Porto
  Novo; Desportivo da Praia = GDC Praia; Desportivo Ribeira Brava = CD e GD Ribeira Brava; Os Sanjoanenses =
  "Sanjoanense" de 2002; a Juventude do Sal (1976, 1999, 2012); a "Académica Boa Vista" do ogol em 2010 = Académico do
  Aeroporto.
- Separados (sem nota que os ligue): o Beira-Mar da Ribeira Grande (Santo Antão Norte, 2006) e o Beira-Mar do Tarrafal
  (Chão Bom, Santiago Norte, 2015); a Juventude do Sal e a Juventude da Furna (Brava, 2013); o Benfica de Santa Cruz
  (Santiago Norte, 2011) e o CD Benfica da Brava (Nossa Senhora do Monte, 2026).
- Nomes curtos que dependem da edição (Edicao.nomes no edicoes.py): "Académica" sozinha é a Académica Operária em 1999 e
  2000 e a Académica do Sal em 2001 (as tabelas das páginas dão a ilha); "Académico" sozinho é o Académico do Aeroporto;
  "Desportivo" sozinho (2005) é o Desportivo Estância Baixo (a tabela: "Desportivo Estância Baixo [Boa Vista]").
- Nomes do ogol: "Acad. Porto Novo", "Atl. São Nicolau", "Est. Amadores", "Ajax da Calheta" (o AJAC, 2017), "Académica do
  Maio" (a Académica da Calheta, 2014), "Varandinha do Tarrafal", "Sanjoanenses Porto Novo". Em 2010 o ogol põe a
  "Académica Boa Vista" nos jogos do Académico do Aeroporto: esses jogos ficam sem par (explicacoes.py).
- Nomes que outro pacote já usa para outro clube ganham a cidade ou a ilha: "Barreirense do Maio" (o Barreirense de
  Portugal, por-1) e "CS Marítimo do Porto Novo" (o Marítimo da Venezuela, ven-1).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

# (cidade, ilha)
MIN = ("Mindelo", "São Vicente")
PRA = ("Praia", "Santiago")
ESP = ("Espargos", "Sal")
SMA = ("Santa Maria", "Sal")
SFI = ("São Filipe", "Fogo")
NSI = ("Nova Sintra", "Brava")
MAI = ("Vila do Maio", "Maio")
SRE = ("Sal-Rei", "Boa Vista")
PNO = ("Porto Novo", "Santo Antão")
RGR = ("Ribeira Grande", "Santo Antão")
RBR = ("Ribeira Brava", "São Nicolau")
TSN = ("Tarrafal de São Nicolau", "São Nicolau")
TAR = ("Tarrafal", "Santiago")
SCZ = ("Santa Cruz", "Santiago")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {}
# país dos clubes que não são de Cabo Verde
PAIS: dict[str, str] = {}

# ilha (ou zona) no fim da chave, opcional
_I = (r"(?: (?:sao vicente|s vicente|boa ?vista|brava|fogo|maio|sal|santiago(?: (?:north|south) zone| norte| sul)?|"
      r"sao tiago|s tiago|santo antao(?: (?:north|south) zone| norte| sul| do sul)?|s antao(?: sul| norte)?|sao antao|"
      r"sao nicolau))?")

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ---------------------------------------------------------------------------------------------- São Vicente
    ("CS Mindelense", rf"(?:clube sportivo |cs )?mindelense(?: mindelo)?{_I}$", MIN, 1900, 2100),
    ("FC Derby", rf"(?:futebol clube |fc )?derby(?: fc)?(?: mindelo)?{_I}$", MIN, 1900, 2100),
    ("Académica do Mindelo", rf"(?:associacao )?academica(?: do)? mindelo{_I}$|academica mindelo sao vicente$", MIN,
     1900, 2100),
    ("GD Amarante", rf"(?:gd |gremio desportivo )?amarantes?(?: mindelo)?{_I}$", MIN, 1900, 2100),
    ("Batuque FC", rf"batuque(?: futebol clube| fc)?(?: mindelo)?{_I}$", MIN, 1900, 2100),
    # ----------------------------------------------------------------------------------------------------- Sal
    ("Académica do Sal", rf"(?:associacao )?academica(?: do)? (?:sal|espargos(?: sal)?)(?: sal)?$", ESP,
     1900, 2100),
    ("Académico do Aeroporto", rf"academico(?: do aeroporto)?(?: do sal)?(?: espargos)?(?: sal)*$|acad sal$", ESP,
     1900, 2100),
    ("SC Santa Maria", rf"(?:sport club |sc )?santa maria(?: santa maria)?{_I}$", SMA, 1900, 2100),
    ("GD Palmeira", rf"(?:gd |grupo desportivo )?(?:da )?palmeira{_I}$", SMA, 1900, 2100),
    ("GD Oásis Atlântico", rf"(?:gd )?oasis(?: atlantico)?(?: santa maria)?{_I}$", SMA, 1900, 2100),
    ("Juventude do Sal", rf"(?:fc |futebol clube )?juventude(?: do)? sal$|(?:fc )?juventude$", ESP, 1900, 2100),
    ("SC Verdun", rf"(?:sport clube |sc )?verdun{_I}$", ESP, 1900, 2100),
    # ------------------------------------------------------------------------------------------------- Santiago
    ("Sporting da Praia", rf"sporting(?: clube| club)?(?: da)?(?: praia)?(?: santiago(?: (?:south zone|sul))?)?$|"
                          rf"sporting santiago$", PRA, 1900, 2100),
    ("Boavista da Praia", rf"(?:fc |boavista futebol clube |boavista fc )?boavista(?: fc)?(?: da)?(?: praia)?"
                          rf"(?: santiago(?: sul)?)?$|fc boavista(?: praia)?(?: santiago)?$|boavista futebol clube(?: da)?(?: praia)?$", PRA, 1900, 2100),
    ("CD Travadores", rf"(?:clube desportivo |cd )?travadores(?: praia)?{_I}$", PRA, 1900, 2100),
    ("Académica da Praia", rf"(?:associacao )?academica(?: da)? praia{_I}$", PRA, 1900, 2100),
    ("Desportivo da Praia", rf"desportivo(?: da)? praia{_I}$|grupo desportivo e cultural da praia{_I}$", PRA, 1900, 2100),
    ("Celtic da Praia", rf"(?:gdrc |gdr )?celtic(?: da praia)?{_I}$", PRA, 1900, 2100),
    ("AD Bairro", rf"(?:ad )?bairro(?: craveiro lopes)?{_I}$|adesba$", PRA, 1900, 2100),
    ("Barcelona do Tarrafal", rf"barcelona(?: tarrafal)?{_I}$", TAR, 1900, 2100),
    ("Estrela dos Amadores", rf"(?:cd )?est(?:relas?)?(?: dos)? amadores(?: tarrafal)?{_I}$", TAR, 1900, 2100),
    ("GD Varandinha", rf"(?:gd )?varandinha(?: do)?(?: tarrafal)?{_I}$", TAR, 1900, 2100),
    ("Beira-Mar do Tarrafal", rf"(?:sc )?beira mar(?: do)?(?: chao bom)?(?: tarrafal)?{_I}$", TAR, 2015, 2100),
    ("Scorpion Vermelho", rf"(?:cd |gdr |gdr do )?scorpions?(?: vermelho)?(?: de)?(?: santa cruz)?{_I}$", SCZ, 1900, 2100),
    ("Benfica de Santa Cruz", rf"benfica(?: de)? (?:sta|santa) cruz{_I}$", SCZ, 1900, 2100),
    ("AJAC", rf"ajac{_I}$|associacao juvenil amigos de calheta$|ajax da calheta$", ("Calheta de São Miguel", "Santiago"), 1900, 2100),
    ("Flor Jovem da Calheta", rf"flor jovem(?: da calheta)?(?: sao miguel)?{_I}$", ("Calheta de São Miguel", "Santiago"),
     1900, 2100),
    ("Grémio Nhagar", rf"gremio(?: desportivo)?(?: de)? nhagar{_I}$", ("Santa Catarina", "Santiago"), 1900, 2100),
    # ----------------------------------------------------------------------------------------------------- Fogo
    ("Académica do Fogo", rf"(?:associacao )?academica(?: do)? fogo(?: sao filipe)?(?: fogo)?$|"
                          rf"academica sao filipe fogo$|acad fogo$|academica fogo$", SFI, 1900, 2100),
    ("Botafogo de São Filipe", rf"botafogo(?: futebol clube| fc)?(?: sao filipe)?{_I}$", SFI, 1900, 2100),
    ("Vulcânico do Fogo", rf"vulcanicos?(?: clube| cf| fc| futebol club)?(?: do fogo)?(?: sao f[ei]lipe)?{_I}$", SFI,
     1900, 2100),
    ("Cutelinho FC", rf"cutelinho(?: fc)?{_I}$", ("Mosteiros", "Fogo"), 1900, 2100),
    ("Spartak d'Aguadinha", rf"(?:adcr )?spartak(?: d)?(?: aguadinha)?{_I}$", SFI, 1900, 2100),
    # ---------------------------------------------------------------------------------------------------- Brava
    ("SC Morabeza", rf"(?:sport club |sport clube |sc )?morabeza{_I}$", NSI, 1900, 2100),
    ("Nô Pintcha", rf"no pintcha{_I}$", NSI, 1900, 2100),
    ("Académica da Brava", rf"academica(?: da)? brava$", NSI, 1900, 2100),
    ("Sporting da Brava", rf"sporting(?: da)? brava$", NSI, 1900, 2100),
    ("Juventude da Furna", rf"(?:sc )?juventude(?: portuaria)?(?: da)? furna{_I}$", ("Furna", "Brava"), 1900, 2100),
    ("CD Corôa", rf"(?:cd )?coroa{_I}$", ("Nossa Senhora do Monte", "Brava"), 1900, 2100),
    ("CD Benfica da Brava", rf"(?:cd )?benfica(?: da brava)?{_I}$", ("Nossa Senhora do Monte", "Brava"), 2026, 2100),
    # ----------------------------------------------------------------------------------------------------- Maio
    ("Onze Unidos", rf"(?:cd |clube desportivo |club desportivo )?onze unidos(?: vila de maio)?{_I}$", MAI, 1900, 2100),
    ("Académico 83", rf"(?:grdc |associacao )?academico ?83{_I}$", ("Porto Inglês", "Maio"), 1900, 2100),
    ("Barreirense do Maio", rf"barreirense(?: fc)?(?: do maio)?{_I}$", ("Barreiro", "Maio"), 1900, 2100),
    ("Académica da Calheta", rf"(?:associacao )?acad(?:emica)?(?: da)? calheta{_I}$|academica do maio$", ("Calheta", "Maio"), 1900, 2100),
    ("ASC Figueirense", rf"(?:asc )?figueirense{_I}$", ("Figueira da Horta", "Maio"), 1900, 2100),
    # ------------------------------------------------------------------------------------------------ Boa Vista
    ("Académica Operária", rf"(?:associacao )?academica(?: e)? operaria(?: da boa vista)?(?: sal rei)?{_I}$|"
                           rf"academica(?: da)? (?:boa ?vista|sal rei)(?: boa vista)?$|"
                           rf"academico sal rei$", SRE, 1900, 2100),   # (o artigo da Wikipédia en: "Académico Sal Rei")
    ("Sal-Rei FC", rf"(?:sport |sc |sport clube )?sal ?rei(?: clube| club| fc)?(?: sal rei)?{_I}$", SRE, 1900, 2100),
    ("Desportivo Estância Baixo", rf"desportivo estancia baixo{_I}$|desportivo$", SRE, 1900, 2100),
    ("Sporting da Boa Vista", rf"sporting(?: club da)? boa vista{_I}$", SRE, 1900, 2100),
    ("SC África Show", rf"(?:sc )?africa show{_I}$", ("Rabil", "Boa Vista"), 1900, 2100),
    ("Onze Estrelas", rf"onze estrelas(?: bofareira)?{_I}$", ("Bofareira", "Boa Vista"), 1900, 2100),
    ("Juventude do Norte", rf"juventude(?: clube)? do norte{_I}$", ("João Galego", "Boa Vista"), 1900, 2100),
    # ---------------------------------------------------------------------------------------------- Santo Antão
    ("Académica do Porto Novo", rf"(?:associacao )?acad(?:emica)?(?: do)? porto novo{_I}$|academica santo antao$", PNO,
     1900, 2100),
    ("Sporting do Porto Novo", rf"sporting(?: club| clube)?(?: do| de)? (?:porto novo|pn){_I}$", PNO, 1900, 2100),
    ("CS Marítimo do Porto Novo", rf"(?:cs )?maritimo(?: porto novo)?{_I}$", PNO, 1900, 2100),
    ("Fiorentina do Porto Novo", rf"(?:gdrc )?fiorentina{_I}$", PNO, 1900, 2100),
    ("Os Sanjoanenses", rf"(?:cf )?(?:os )?sanjoanenses?(?: porto novo)?{_I}$", PNO, 1900, 2100),
    ("Rosariense", rf"rosariense(?: clube)?(?: da ribeira grande)?{_I}$", RGR, 1900, 2100),
    ("Beira-Mar da Ribeira Grande", rf"(?:clube desportivo )?beira mar(?: ribeira grande)?{_I}$", RGR, 1900, 2014),
    ("Sinagoga FC", rf"sinagoga(?: fc)?{_I}$", RGR, 1900, 2100),
    ("UD Santo Crucifixo", rf"(?:ud )?santo crucifixo{_I}$", RGR, 1900, 2100),
    ("Paulense", rf"paulense(?: dc| desportivo clube)?{_I}$", ("Pombas", "Santo Antão"), 1900, 2100),
    ("Os Foguetões", rf"(?:cd )?(?:os )?foguetoes{_I}$", ("Eito", "Santo Antão"), 1900, 2100),
    ("Solpontense", rf"solpo(?:n)?tense(?: fc)?(?: ponta do sol)?{_I}$", ("Ponta do Sol", "Santo Antão"), 1900, 2100),
    # ---------------------------------------------------------------------------------------------- São Nicolau
    ("SC Atlético", rf"(?:sc |sport club )?atl(?:etico)?(?: ribeira brava)?{_I}$", RBR, 1900, 2100),
    ("FC Ultramarina", rf"(?:fc |futebol club )?ultramarina(?: tarrafal)?{_I}$", TSN, 1900, 2100),
    ("Desportivo Ribeira Brava", rf"(?:cd |gd |desportivo )?ribeira brava{_I}$", RBR, 1900, 2100),
    ("FC Belo Horizonte", rf"(?:fc )?belo horizonte{_I}$", ("Juncalinho", "São Nicolau"), 1900, 2100),
]

CLUBES: dict[str, tuple[str, str]] = {nome: lugar for nome, _, lugar, _, _ in _DADOS}
REGRAS: list[tuple[str, str, int, int]] = [(rx, nome, a0, a1) for nome, rx, _, a0, a1 in _DADOS]


def _regra(k: str, ano: int) -> str | None:
    for rx, nome, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.match(rf"^(?:{rx})", k):
            return nome
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido). Os parênteses do fim
    (a cidade e a ilha: "Botafogo (São Filipe) (Fogo)") valem primeiro como parte do nome; sem regra assim, saem."""
    if not nome:
        return None
    if nome.strip() in EXATOS:
        return EXATOS[nome.strip()] or None
    nome = re.sub(r"\s*\[[^\]]*\]", " ", nome)
    nome = re.sub(r"\s*\(\?!?\)", "", nome)
    nome = re.sub(r"[*.]+$", "", nome).strip()
    if cidade:
        if (r := _regra(chave(f"{nome} {cidade}"), ano)):
            return r
    if "(" in nome and (r := _regra(chave(nome), ano)):
        return r
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    return _regra(chave(nome), ano)
