# Plano de correção — grupo EUB (tur-1, gre-1, cyp-1), 03/12/2026

Ordem: gravidade x tamanho x custo. Nenhum erro é sistemático a ponto de parar a coleta, mas dois padrões valem
para as próximas ligas (ver o fim).

## coleta-europa

### coleta/tur-1/antigo.py
1. **TUR1-001** (alta, no ar) — 1946 Millî Küme: ignorar a tabela do grupo regional de Istambul; ordem da RSSSF.
2. **TUR1-003** (média) — 1945 Millî Küme: ordem da RSSSF (Beykoz 6º).
3. **TUR1-011** (baixa) — traduzir os nomes de grupo em inglês (1933 e 1957/58) junto com o PN4-013.
4. **TUR1-008** (baixa) — artilheiros da era antiga pela lista da Wikipédia turca.

### coleta/tur-1/importar.py
5. **TUR1-002** (alta, só banco) — rebaixados de 1962/63 (Vefa, Karagümrük, Yeşildirek, Şekerspor).
6. **TUR1-004** (média) — CORRECOES 1199753 e 1199908: mando ao contrário (transfermarkt e Wikipédia turca).
7. **TUR1-005** e **TUR1-006** (média) — datas da rodada 15 de 2011/12 e de Denizlispor x Gaziantepspor 2002/03
   (transfermarkt).
8. **TUR1-012** (baixa) — observação de 1963/64 (Karşıyaka rebaixado pela derrota no tribunal).
9. **TUR1-007**, **TUR1-009** (baixa) — conferir o 4-1 de 2011/12 e os 18 ou 19 gols do Hakan Şükür em 1998/99.

### coleta/comum-europa/documentar.py
10. **TUR1-013** (baixa) — contar só títulos oficiais e atualizar a observação da competição turca.

### coleta/gre-1/importar.py
11. **GRE1-001** (alta, no ar; depois de D-EUB-1) — 2007/08 a 2016/17: 2º-5º pela ordem do play-off europeu (como já é
    feito desde 2019/20).
12. **GRE1-003** (alta, só banco) — Chalkidona 2004/05 sem marca de rebaixado (fusão).
13. **GRE1-004** (média) — 2019/20: punição de Xanthi e Panionios contada duas vezes.
14. **GRE1-006** (média) — data de Aris x Panserraikos (2023/24) pelo transfermarkt.

### coleta/gre-1/antigo.py
15. **GRE1-002** (alta, no ar) — 1932/33: AEK 1-2 Aris; Olympiacos x AEK 2-0 awd; vice Aris (Wikipédia grega).
16. **GRE1-005** (média) — datas de 1945/46 pela Wikipédia grega; aproveitar e conferir as datas das outras temporadas
    da era antiga com fichas (a grega cita os jornais).
17. **GRE1-007** (média) — ordem de 1957/58 (9º-11º) pela Wikipédia grega.

### coleta/cyp-1/importar.py
18. **CYP1-004** (alta, só banco) — rebaixados: tirar a marca de 12 clubes que se retiraram ou se fundiram (notas da
    RSSSF).
19. **CYP1-001** e **CYP1-002** (média, 1959/60 no ar) — casar a tabela da RSSSF pelo nome; ordem de 1959/60 e 1938/39.
20. **CYP1-003** (baixa) — nomes de fonte trocados (sai junto com o item 19).
21. **CYP1-005** (baixa) — artilheiros de 2020/21, 2022/23 e 2023/24 (leitor de cyptops.html).

## banco-painel

### baixar_escudos.py / data/escudos/
22. **TUR1-010** (baixa) — escudos errados de Eskişehirspor, Adalet e Şekerspor (vêm do código do ogol).
23. **GRE1-008** (baixa) — AO Kerkyra com o escudo do PAE Kerkyra; Pierikos, Fostiras e outros sem escudo.
24. **CYP1-006** (baixa) — EPA, Pezoporikos, APOP Paphos, Çetinkaya, Evagoras sem escudo.

## Padrões que valem para as próximas ligas (coleta Europa)
- **Regra "rebaixado = não está na temporada seguinte"** marca como rebaixado quem se retirou ou se fundiu (CYP1-004,
  GRE1-003) e esquece temporadas com grupos (TUR1-002). Conferir contra a caixa "relegated" da Wikipédia e as notas da
  RSSSF ao fechar cada liga (D-18c já diz que fusão não é rebaixamento).
- **Casar tabela publicada pela posição** troca clubes quando as fontes discordam da ordem (CYP1-001/002/003). Casar
  sempre pelo nome (como o `casar_rs` do pol-1).
- **Correção pelo football-data** pode inverter o mando (TUR1-004): conferir o mando com uma 3ª fonte (transfermarkt).
