"""RC4/G1: cadastro (CL-023, CL-024, CL-025, CL-028, CL-029, RC-002, QC-009)."""
from comum import *
con = banco()
cid = {"Aliança": "Campos dos Goytacazes", "América-CE": "Fortaleza", "América-SC": "Joinville", "Auto Esporte-PI": "Teresina", "Bonsucesso": "Rio de Janeiro",
 "Botafogo-BA": "Salvador", "CEUB": "Brasília", "Calouros do Ar": "Fortaleza", "Central-RJ": "Barra do Piraí", "Cruzeiro do Sul-DF": "Brasília", "Defelê-DF": "Brasília",
 "Eletrovapo-RJ": "Niterói", "Estrela do Mar-PB": "João Pessoa", "Ferroviário-MA": "São Luís", "Ferroviário-PR": "Curitiba", "Fonseca-RJ": "Niterói",
 "Foz do Iguaçu EC": "Foz do Iguaçu", "Guanabara-DF": "Brasília", "Guarapari": "Guarapari", "Leônico-BA": "Salvador", "Liga da Marinha": "Rio de Janeiro",
 "Maguari": "Fortaleza", "Manufatora": "Niterói", "Metropol": "Criciúma", "Olímpico-AM": "Manaus", "Paula Ramos-SC": "Florianópolis", "Perdigão": "Videira",
 "Rabello-DF": "Brasília", "Rodoviária": "Manaus", "Santa Cruz-SE": "Estância", "Serrano": "Petrópolis", "Siderúrgica": "Sabará", "Sport Belém": "Belém",
 "São Domingos": "Marechal Deodoro", "Água Verde": "Curitiba", "Comercial-PR": "?", "Nacional-GO": "?", "Santo Antônio-ES": "?", "Americana": "Americana", "GE Maringá": "Maringá", "Malutrom": "?", "Ferroviário do Recife": "Recife"}
print("== CL-029 cidades")
ok = falta = 0
for n, c in cid.items():
    r = con.execute("SELECT nome, cidade, regiao FROM clube WHERE nome=?", (n,)).fetchall()
    if not r:
        r2 = con.execute("SELECT c.nome, c.cidade, c.regiao FROM clube_nome cn JOIN clube c USING(clube_id) WHERE cn.nome=?", (n,)).fetchall()
        print("   (nome_fonte)", n, r2[:2]); continue
    print("  ", r[0], "esperado:", c)
    if r[0][1]: ok += 1
    else: falta += 1
print("  com cidade:", ok, "sem:", falta)
# clubes das Séries A e B sem cidade
q = """SELECT DISTINCT cl.nome FROM clube cl JOIN classificacao_final cf USING(clube_id) JOIN edicao e USING(edicao_id) JOIN competicao c USING(competicao_id)
       WHERE c.slug IN ('bra-serie-a','bra-serie-b') AND (cl.cidade IS NULL OR cl.cidade='') ORDER BY 1"""
v = [r[0] for r in con.execute(q)]
print("  A/B sem cidade agora:", len(v), v)
print("== CL-024 escudos")
import os
for n in ["Oeste", "União Bandeirante", "Central-RJ", "Ferroviário do Recife", "Rodoviária", "Serrano"]:
    r = con.execute("SELECT nome, escudo FROM clube WHERE nome=?", (n,)).fetchall()
    print("  ", n, r)
print("== CL-023 / QC-009 / RC-002 / CL-028")
for n in ["Rive A.C.", "Espírito Santo FC", "Gálatas Esporte Clube", "Manchete", "Santo Amaro-PE", "Operário-MT", "EC Operário-MT", "CEOV Operário", "Botafogo-DF", "AA Araguaia", "Alegrense", "Araguaia"]:
    print("  ", n, con.execute("SELECT clube_id, nome, regiao, cidade, escudo FROM clube WHERE nome=?", (n,)).fetchall())
print("  cidades com ' De '/' Do '/' Da ':", con.execute("SELECT nome, cidade FROM clube WHERE cidade GLOB '* De *' OR cidade GLOB '* Do *' OR cidade GLOB '* Da *' OR cidade LIKE 'Divinopolis%' OR cidade LIKE '%Espirito Santo%'").fetchall()[:40])
