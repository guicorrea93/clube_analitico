# Perguntas ao Guilherme: revisão do inventário, grupo INVO (OFC e MUNDO), 30/12/2026

### INVO-D1 Como ligar ao inventário um pacote que junta várias ligas (nzl-2, ncl-2)

- **Hoje:** o `juntar_inventario.py` dá um slug por linha. O nzl-2 ("Ligas Regionais da Nova Zelândia", o 2º nível) junta como grupos a Northern, a Central e a Southern League (1970-2020), a Mainland/Canterbury Premiership, a FootballSouth, a Capital Premier e a Central Federation League, a NRFL Championship e a Central League 2. Só a Northern League tem o slug nzl-2. As outras 8 linhas estão como "falta", e 4 delas estão no 1º lote ou logo depois (INVO-001 a 008). O ncl-2 faz o mesmo com as PH de Lifou, Maré e Ouvéa (INVO-009 a 011).
- **Opção A:** cada linha cujos jogos estão no pacote vira `parte_de` de uma linha de conjunto (por exemplo, "Ligas regionais (2º nível)", NZL, regional, d2, slug nzl-2), com a relação dizendo os anos que estão no pacote. Saem da lista, e o que faltar delas vira ajuste do pacote.
- **Opção B:** as linhas ficam como competições próprias, mas o `juntar` aceita o mesmo slug em várias linhas (coleta=temos), e a observação de cada uma diz os anos de cada pacote (nzl-2 e fase regional do nzl-1). Os anos que faltam (Central e Southern de 1968-1969 e 2021, NRFL Championship de 1965-2020, Capital e Central Federation nos anos de 3º nível) ficam na lista com a nota "o resto está no nzl-2".
- **Prova:** data/coleta/nzl-2/pacote/partidas.csv (grupos e anos nos achados); competicao.json do nzl-2 e do ncl-2 ("as ligas regionais em paralelo, que aqui são os grupos de uma edição por ano"); ofc-decisoes.md, frente NZL, decisão 1 ("O slug fica só na Northern League (o juntar dá um slug por linha)"); https://en.wikipedia.org/wiki/Mainland_Premier_League
- **Recomendação:** B. O título de cada liga é regional e próprio (decisão 1 da frente NZL), por isso a linha deve continuar como competição, mas a coleta precisa ver que os jogos já existem. Antes de qualquer outra coisa: tirar a Central League do 1º lote da Oceania.
- **Ids:** nzl-reg-northern-league, nzl-reg-central-league, nzl-reg-southern-league, nzl-reg-nrfl-championship, nzl-reg-central-league-2, nzl-can-canterbury-premiership-league, nzl-sou-footballsouth-premier-league, nzl-nsn-nelson-bays-premiership-league, nzl-cap-capital-premier, nzl-cen-central-federation-league, ncl-lif-championnat-de-lifou, ncl-mar-championnat-de-mare, ncl-ouv-championnat-d-ouvea.

### INVO-D2 Divisões de baixo da liga da cidade de Port Vila

- **Hoje:** Port Vila Premier League (d3), First Division (d4) e Second Division (d5) estão no inventário, na camada 5 (posições 56, 66 e 80). Pela mesma regra ("de liga de cidade, só a 1ª divisão", guia seção 4 e COMECE-AQUI 3.4), o inventário cortou a HFA Division One e Two de Honiara e a Fes Divisen de Luganville.
- **Opção A:** tiram-se as três, como em Honiara e Luganville.
- **Opção B:** ficam, como exceção registrada: a Port Vila Football League é o 2º nível nacional (van-2), e as divisões de baixo têm acesso a ela, então são o 3º ao 5º nível do país.
- **Prova:** https://www.rsssf.org/tablesv/vanuatuchamp.html; observações de sol-ct-honiara-fa-league e van-lug-luganville-football-league; ofc-decisoes.md, frente VAN, decisão 7.
- **Recomendação:** B, mas com a mesma regra escrita no guia e aplicada a Honiara e Luganville (se as divisões de baixo deles também dão acesso à 1ª da cidade que alimenta o nacional, entram; se não, saem as de Port Vila também). Hoje as três decisões se contradizem.
- **Ids:** van-pvl-port-vila-premier-league, van-pvl-port-vila-first-division, van-pvl-port-vila-second-division.

### INVO-D3 Antigos membros associados da OFC (Niue, Palau, Micronésia)

- **Hoje:** não há nenhuma linha de Niue, Palau ou Micronésia, e o assunto não aparece nas dúvidas nem nas decisões.
- **Opção A:** ficam fora (não são membros hoje, e a FIFA não os reconhece).
- **Opção B:** entram com a 1ª divisão de cada (camada 2), como os países e territórios que já não estão na confederação (URS, YUG, ANT), com a nota "membro associado da OFC de ... a ...".
- **Prova:** https://en.wikipedia.org/wiki/Oceania_Football_Confederation (Niue 1983-2021, Palau 2006-2023, Micronésia desde 2006); https://www.rsssf.org/tablesn/niuechamp.html (campeões de 1985 a 2025, muitos anos desconhecidos); https://www.rsssf.org/tablesp/palauchamp.html (2004-2016).
- **Recomendação:** B para Niue e Palau, que têm lista de campeões, na cauda da camada 2 (depois do Kiribati). A Micronésia só com fonte (as ligas são de cada estado).
- **Ids:** inventario (linhas novas NIU, PLW, FSM).
