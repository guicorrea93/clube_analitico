"""Testa a carga de um pacote numa CÓPIA do banco (o db/futebol.db não é tocado: só leitura).

Antes, as travas (revisão de 24/12: SMN1-003, TCA1-002, ARU1-003, SXM1-001, GRN1-008):
- as do teste comum (coleta/comum/testar_carga.py): nome só de dígitos ou com caractere quebrado, data com ano 0000, data que
  não existe, data fora da temporada e jogo em dobro. O jogo em dobro que existe de verdade (dois jogos no mesmo dia: "both
  matches between HAB and SWA Sharks FC were to be played at Apr 7", tca-1 2012) sai da trava pela lista
  explicacoes.DOBROS_OK da liga: [(temporada, data, mandante, visitante, motivo)];
- nome único (D-35): o nome do clube, sem acento, caixa, pontuação e espaço, igual ao de um clube de outro país no banco ou no
  pacote de outra liga ("Riverplate" de Aruba = "River Plate" da Argentina; "Hot Spurs" = "Hotspurs" de Gana): o painel junta
  os dois na tela do clube e no escudo. O nome leva o país entre parênteses ("Riverplate (Aruba)").
Com trava, a carga não é feita e o teste termina com "-> TRAVADO" (código de saída 1).

Depois copia o banco para a pasta temporária (na cópia, a posição da classificação final aceita vazio: o rebaixado sem
posição, RC5-193), carrega o pacote com futebol/carregar_pacotes.py e mostra a conferência do
carregador ("mex-1: N edições, N jogos, ... -> OK"). Por fim a conferência do pacote (conferir_pacote.py): sai com código 1 se
algum clube jogou na fase de liga e não está na classificação; e avisa a edição dada como "sem jogos" que tem jogos no ogol do
cache da coleta (data/cache/ogol-<slug>/, baixado para os escudos: CAY1-007, GUF1-002).

Uso (da raiz do clube_analitico): python coleta/comum-concacaf/testar_carga.py mex-1 <pasta temporária, ex. o scratchpad>
"""
from __future__ import annotations

import csv
import importlib.util
import json
import re
import sqlite3
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(RAIZ / "futebol"))
sys.path.insert(0, str(Path(__file__).resolve().parent))


def _travas_comuns(slug: str) -> tuple[list[str], list[str]]:
    """As travas de coleta/comum/testar_carga.py (carregado pelo caminho: o nome do módulo é o mesmo deste)."""
    spec = importlib.util.spec_from_file_location("testar_carga_comum", RAIZ / "coleta" / "comum" / "testar_carga.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.travas(slug)


def _chave(nome: str) -> str:
    """Nome sem acento, caixa, pontuação e espaço (D-35): "Hot Spurs" e "Hotspurs" dão a mesma chave."""
    s = unicodedata.normalize("NFKD", nome or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "", s)


def _dobros_ok(slug: str) -> list[tuple]:
    """explicacoes.DOBROS_OK da liga (os dois jogos existem)."""
    arq = RAIZ / "coleta" / slug / "explicacoes.py"
    if not arq.exists():
        return []
    spec = importlib.util.spec_from_file_location(f"explicacoes_{slug.replace('-', '_')}", arq)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return list(getattr(mod, "DOBROS_OK", []))


def nomes_repetidos(slug: str) -> list[str]:
    """Clubes do pacote com a mesma chave (D-35) de um clube de outro país, no banco ou no pacote de outra liga."""
    pac = RAIZ / "data" / "coleta" / slug / "pacote"
    meus = list(csv.DictReader(open(pac / "clubes.csv", encoding="utf-8")))
    outros: dict[str, set[tuple[str, str]]] = {}
    db = sqlite3.connect(f"file:{RAIZ / 'db' / 'futebol.db'}?mode=ro", uri=True)
    for nome, pais in db.execute("select c.nome, p.codigo from clube c left join pais p on p.pais_id = c.pais_id"):
        outros.setdefault(_chave(nome), set()).add((nome, pais or ""))
    db.close()
    for arq in (RAIZ / "data" / "coleta").glob("*/pacote/clubes.csv"):
        if arq.parent.parent.name == slug:
            continue
        for r in csv.DictReader(open(arq, encoding="utf-8")):
            outros.setdefault(_chave(r["clube"]), set()).add((r["clube"], r.get("pais") or ""))
    saida = []
    for r in meus:
        for nome, pais in sorted(outros.get(_chave(r["clube"]), ())):
            if pais and pais != r.get("pais"):
                saida.append(f"nome igual pela chave da D-35: {r['clube']!r} ({r.get('pais')}) e {nome!r} ({pais})")
    return sorted(set(saida))


def sem_jogos_com_ogol(slug: str) -> list[str]:
    """Edições sem jogos no pacote cujo ogol do cache tem jogos (CAY1-007, GUF1-002): só aviso."""
    pac = RAIZ / "data" / "coleta" / slug / "pacote"
    cache = RAIZ / "data" / "cache" / f"ogol-{slug}"
    menu = cache / "edicoes.json"
    if not menu.exists():
        return []
    com_jogos = {r["temporada"] for r in csv.DictReader(open(pac / "partidas.csv", encoding="utf-8"))}
    eds = [r["temporada"] for r in csv.DictReader(open(pac / "edicoes.csv", encoding="utf-8"))]
    try:
        temporadas = json.loads(menu.read_text(encoding="utf-8"))
    except ValueError:
        return []
    saida = []
    for t in (temporadas if isinstance(temporadas, list) else []):
        nome, ident = (t.get("temporada") or t.get("nome") or ""), str(t.get("id") or "")
        arq = cache / f"{ident}.json"
        if not ident or not arq.exists():
            continue
        try:
            jogos = json.loads(arq.read_text(encoding="utf-8"))
        except ValueError:
            continue
        jogos = jogos if isinstance(jogos, list) else jogos.get("jogos", []) if isinstance(jogos, dict) else []
        n = sum(1 for g in jogos if isinstance(g, dict) and g.get("gols_mandante") is not None)   # (só os com placar)
        alvo = next((x for x in eds if x == nome or x.replace("/", "-") == nome or x[:4] == nome[:4] and len(nome) <= 7), None)
        if n and alvo and alvo not in com_jogos:
            saida.append(f"{alvo}: sem jogos no pacote, {n} no ogol do cache (temporada {nome} do ogol, {arq.name})")
    return saida


def _posicao_vazia(copia: sqlite3.Connection) -> None:
    """Na CÓPIA do banco, a posição da classificação final passa a aceitar vazio: o rebaixado sem posição (D-38/D-134) vai
    para o pacote sem número (RC5-193), e o agente 1 aceita isso no esquema dele. Enquanto o esquema do banco não mudar, o
    teste refaz só a tabela da cópia."""
    sql = copia.execute("select sql from sqlite_master where type = 'table' and name = 'classificacao_final'").fetchone()
    novo = re.sub(r"(\bposicao\s+INTEGER)\s+NOT NULL", r"\1", sql[0], count=1) if sql else None
    if not novo or novo == sql[0]:
        return
    extras = [s for (s,) in copia.execute("select sql from sqlite_master where tbl_name = 'classificacao_final' and "
                                          "type in ('index', 'trigger') and sql is not null")]
    copia.executescript("PRAGMA legacy_alter_table = ON;\n" +
                        re.sub(r"CREATE TABLE\s+classificacao_final", "CREATE TABLE _cf_nova", novo, count=1) + ";\n"
                        "INSERT INTO _cf_nova SELECT * FROM classificacao_final;\nDROP TABLE classificacao_final;\n"
                        "ALTER TABLE _cf_nova RENAME TO classificacao_final;\n" + ";\n".join(extras) + (";" if extras else ""))


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    slug, pasta = sys.argv[1], Path(sys.argv[2])
    pasta.mkdir(parents=True, exist_ok=True)
    trava, _aviso = _travas_comuns(slug)
    ok = _dobros_ok(slug)
    if ok:   # (o jogo em dobro que existe de verdade: a lista da liga)
        trava = [t for t in trava if not (t.startswith("jogo em dobro") and
                                          any(x[0] in t and x[1] in t and x[2] in t and x[3] in t for x in ok))]
    trava += nomes_repetidos(slug)
    if trava:
        for t in trava[:60]:
            print("   trava:", t)
        print(f"{slug}: {len(trava)} travas -> TRAVADO")
        sys.exit(1)
    origem = sqlite3.connect(f"file:{RAIZ / 'db' / 'futebol.db'}?mode=ro", uri=True)
    copia = sqlite3.connect(pasta / f"teste_{slug}.db")
    origem.backup(copia)
    origem.close()
    _posicao_vazia(copia)
    import carregar_pacotes
    carregar_pacotes.carregar(copia, slug)
    copia.commit()
    copia.close()
    # conferência do pacote (revisão de 03/12): clube que jogou na fase de liga e não está na classificação
    import conferir_pacote
    fora = conferir_pacote.clubes_fora(slug)
    soltas = conferir_pacote.linhas_soltas(slug)
    print(f"conferência: {len(fora)} clube(s) fora da classificação, {len(soltas)} linha(s) de tabela não lidas"
          f" (detalhe: python coleta/comum-concacaf/conferir_pacote.py {slug})")
    for t, c, n in fora:
        print(f"   FORA DA CLASSIFICAÇÃO  {t}: {c} ({n} jogos)")
    for a in sem_jogos_com_ogol(slug):
        print("   aviso (ogol):", a)
    if fora:
        sys.exit(1)


if __name__ == "__main__":
    main()
