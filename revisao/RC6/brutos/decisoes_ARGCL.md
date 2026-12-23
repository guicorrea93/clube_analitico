### ARGCL-D1 A Copa de la Superliga (2019 e 2020) fica junto com a Copa de la Liga Profesional (2020-2024)?
- **Hoje:** o pacote `arg-copa-liga` junta dois troféus numa competição só, como no escopo A aprovado em 23/12: a Copa de
  la Superliga 2019 (Tigre) e 2020 (abandonada, sem campeão) e a Copa de la Liga Profesional 2020-2024 (Boca, Colón, Boca,
  Rosario Central, Estudiantes). No mesmo dia, nas supercopas, valeu a opção B: "uma competição por troféu, como a AFA e a
  Liga Profissional contam os títulos".
- **Opções:**
  - A) manter como está (o escopo A aprovado): uma competição "Copa da Liga Argentina" com 7 edições;
  - B) separar a Copa de la Superliga numa competição própria (2 edições: 2019 Tigre; 2020 sem campeão) e deixar na
    `arg-copa-liga` só as 5 da Copa de la Liga Profesional, como a opção B das supercopas.
- **Prova:** a Wikipédia es diz que a Copa de la Liga Profesional "cuya primera edición tomó el nombre de Copa Diego
  Armando Maradona" (2020) e chama a de 2024 de "quinta y última edición"; a lista de campeões da es e a da en começam em
  2020 (https://es.wikipedia.org/wiki/Copa_de_la_Liga_Profesional ; https://en.wikipedia.org/wiki/Copa_de_la_Liga_Profesional).
  A Copa de la Superliga tem páginas próprias (https://es.wikipedia.org/wiki/Copa_de_la_Superliga_2019 ;
  https://en.wikipedia.org/wiki/2019_Copa_de_la_Superliga). O inventário (docs/inventario/rodada4-decisoes-arg.md, item 15)
  já anotava "antecessoras sem unificação". Já no Trofeo de Campeones a es conta a edição de 2019 (Superliga) como a 1ª e
  a de 2020 como a "II edición" (https://es.wikipedia.org/wiki/Trofeo_de_Campeones_de_la_Liga_Profesional_2020), e por isso
  a `arg-trofeo-campeones` com 2019 não entra nesta pergunta.
- **Recomendação:** B. É a regra da opção B (um troféu, uma competição) e é como as duas Wikipédias e a Liga contam: o
  painel não mostraria o Tigre 2019 como campeão da "Copa da Liga". O custo é pequeno: só configuração
  (`coleta/arg-copa-liga/importar.py`, as duas edições da Superliga num pacote novo); os jogos não mudam. Se preferir A,
  basta uma nota na competição dizendo que junta os dois troféus.
- **Ids:** nenhum achado (é escolha de escopo); edições 2019 e "2020 Superliga" da `arg-copa-liga`.
