# Decisões para o Guilherme: Campeonato Mauritano (`mtn-1`), 1ª revisão (16/12/2026)

### MTN1-D1 2024/25: os convidados do Sudão (Al-Hilal de Omdurman e Al-Merreikh), como mostrar?
- **Hoje:** o pacote diz "decisão do Guilherme, 16/12, opção A" (`FORA_DO_TITULO` em `coleta/mtn-1/importar.py`), mas
  não há registro em `docs/revisao/decisoes-guilherme.md` nem em `docs/coleta/pedidos-africa.md`. Os 240 jogos entram
  (os dos convidados também). A tabela é a da página: Al-Hilal 1º (67 pts, sem situação, "champion d'honneur"), FC
  Nouadhibou 2º e campeão, Chemal FC 3º e vice, Al-Merreikh 6º. Os dois clubes são os da `sdn-1` e passam a ter a
  `mtn-1` nas competições deles.
- **Opção A:** confirmar como está. O painel precisa usar o campeão da edição e não o 1º da tabela (Resumo, Pódio,
  avisos).
- **Opção B:** os jogos entram, mas os dois convidados saem da tabela e vão para a lista de baixo (D-38, "jogaram nesta
  edição, fora da classificação final"). O FC Nouadhibou fica em 1º e o Chemal FC em 2º. É mais simples para o painel,
  mas a tabela deixa de ser a publicada.
- **Prova:** https://www.rsssf.org/tablesm/maurchamp.html (l.72-74: "FC Nouadhibou finished second behind Sudanese
  guest side Al-Hilal (Omdurman), but were awarded the championship title (whereas Al-Hilal were proclaimed the champion
  d honneur)"); https://www.rsssf.org/tablesm/maur2025.html (tabela final);
  https://fr.wikipedia.org/wiki/Championnat_de_Mauritanie_de_football_2024-2025 (a mesma tabela, com o Al-Hilal em 1º).
- **Recomendação:** A. É a tabela das duas fontes, e a coleta já grava o campeão certo. O agente 1 confere as telas na
  carga (MTN1-021).
- **Ids:** MTN1-022, MTN1-021.

### MTN1-D2 Clubes de Rosso, Kaédi e Nouakchott com nomes parecidos: juntar?
- **Hoje:** a coleta deixou separados, "sem fonte que os junte":
  - a) FC Trarza (2006/07 a 2009) e FC Legwareb-Trarza (2011/12);
  - b) Trarza AC Médine (2019/20 a 2022/23) e FC Trarza Nadi Sporting (2013/14);
  - c) ADK Moderne (Kaédi, 2013/14 e 2014/15) e Kaédi FC (2017/18 em diante);
  - d) Amicale Douanes (1988; "AS Amical Douanes" na 1ª de 1999) e AS Douanes (2021/22 em diante).

  O FC Legwareb-Trarza = FC Trarza Nadi Sporting não entra aqui: a Wikipédia fr diz que é troca de nome (D-29 a (3);
  achado MTN1-005).
- **Opção A:** como está (separados), com uma nota em cada um, até aparecer uma fonte que diga "mudou de nome".
- **Opção B:** juntar, pela D-29 a (3), mesma cidade:
  - a) e c) com base no Soccerway, que usa o mesmo clube: FC Trarza em 2009 e em 2011-2012 (id QaV9tzgs); "Kaedi"
    de 2013-2014 a 2025-2026 (id ETK1WIMp);
  - b) pela Wikipédia en, que liga "ASC Médine Trarza" ao artigo "ASC Trarza Nadi Sporting";
  - d) só pelo nome.
- **Prova:**
  - https://www.soccerway.com/mauritania/ligue-1-2011-2012/results/ e
    https://www.soccerway.com/mauritania/ligue-1-2009/results/ (a, FC Trarza);
  - https://www.soccerway.com/mauritania/ligue-1-2013-2014/results/ e
    https://www.soccerway.com/mauritania/ligue-1-2017-2018/results/ (c, Kaedi);
  - https://en.wikipedia.org/wiki/ASC_Trarza_Nadi_Sporting (b): é um esboço que cita ao mesmo tempo o Soccerway do FC
    Trarza (QaV9tzgs) e o do Nadi Sporting (O4kAkFeh), uma fonte confusa;
  - https://en.wikipedia.org/wiki/2022%E2%80%9323_Super_D1 (b);
  - https://www.rsssf.org/tablesm/maur99.html l.24 (d).

  Contra a junção:
  - a) o FC Trarza caiu em 2009 e o Legwareb-Trarza subiu em 2011 ("Promu de D2", fr 2011-2012);
  - b) o Médine subiu em 2019 como "ASC Médine (Rosso)" (maur2019 l.560);
  - c) o ADK Moderne caiu em 2015 e o Kaédi FC subiu em 2017 como campeão da 2ª divisão (maur2017 l.779);
  - o Soccerway erra a identidade nesta liga: chama o Zem Zem (= Nouakchott King's) de "Teyarett" em 2011-2012.
- **Recomendação:** A nas quatro. O Soccerway e o esboço da en não bastam: o próprio Soccerway confunde clubes nesta
  liga.
- **Ids:** MTN1-019 (e MTN1-005, que já tem fonte).
