"""Grava os relatórios curtos da 1ª revisão (23/12/2026) das quatro supercopas argentinas em docs/revisao/<slug>.md.
Uso: python -I revisao/ARGSC/gera_relatorios.py"""
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
E = ("- {n} clubes, nenhum novo: todos no banco com o mesmo nome, cidade e região, país ARG e jogos na arg-1; nenhum homônimo "
     "nos pacotes de outros países.\n")
C = ("- Varredura (`revisao/ARGCL/varredura_pacote.py`): nada. Teste de carga: OK nos dois (banco de teste apagado). Nenhum "
     "jogo em dobro com a arg-1 (pacote e banco; `revisao/ARGCL/duplica_arg1_saida.txt`).\n")
F = "## F. Painel\n- Não está no banco nem no site (https://clubeanalitico.pages.dev/dados/{s}.js devolve a página inicial).\n"

DOCS = {
    "arg-supercopa": f"""# Revisão: Supercopa Argentina (`arg-supercopa`)

Data: 23/12/2026 (1ª revisão; prefixo ARGSC). Agente dono: coleta América do Sul. Pacote revisado: commit `f85af3ff`
(`git log --oneline -1 -- data/coleta/arg-supercopa/pacote`). Ainda fora do banco e do site.

**Resumo.** 12 edições, 12 jogos (2012-2019 e 2022-2025; 2020 e 2021 não disputadas, certo): campeão, vice, data, placar,
pênaltis, prorrogação e local das 12 finais batem com a Wikipédia es, e 10 com a ESPN. Achados: 3 baixos (o autor "PK
Sand", o local só na observação, artilheiros de fonte única pela D-75). Nenhuma pergunta.

## A. Edições e títulos
- As 12 finais contra a página de cada edição na Wikipédia es e a lista da en: campeão 12/12, vice (o outro finalista)
  12/12, data 12/12, placar 12/12; pênaltis de 2012 (3-4) e 2018 (6-5) certos; prorrogação só em 2025 (3-2, 2-2 nos 90
  min; "aet" na observação; ESPN `STATUS_FINAL_AET`).
- ESPN (liga `arg.supercopa`, `revisao/ARGSC/baixar_espn_dias.py`): 10 de 10 com par iguais em placar e data (2014-2025;
  2012 e 2013 não estão na ESPN); em 2014 a ESPN põe o Huracán como mandante (campo neutro, sem efeito).
- Ano da edição = ano do troféu: certo nas 12 (2013 jogada em 31/01/2014, 2019 em 04/03/2021, 2024 em 06/09/2025, 2025 em
  12/11/2026, com a data real no jogo). A RSSSF chama a de 2018 de "2017/2018"; o pacote usa 2018, como a es.
- Quem jogou: 2015 o San Lorenzo como vice da liga (o Boca ganhou as duas), 2014 o River pela Copa Campeonato, 2025 o
  Estudiantes pelo Trofeo de Campeones: como na es. Edições sem jogo: nenhuma (2020 e 2021 "not held" na en), por isso
  nenhum `fonte_titulo`.

## B. Classificação
- Campeão 1º e vice 2º nas 12. Ok.

## C. Jogos
- Local: os 12 batem com a es (Catamarca, La Punta, San Juan, Córdoba, La Plata, Mendoza 2x, Santiago del Estero 2x,
  Córdoba, Rosario, Córdoba), mas ficam só na observação, em formatos diferentes → **ARGSC-002**.
{C}
## D. Gols e artilheiros
- Autores em 2013, 2014, 2016 e 2017 (7 gols), conferidos com a es (nomes iguais; minuto com 1 de diferença em 3). "PK
  Sand" (2016) → **ARGSC-001**. Artilheiros de fonte única → **ARGSC-003** (D-75).

## E. Clubes
{E.format(n=13)}
{F.format(s="arg-supercopa")}
## Fontes
- https://es.wikipedia.org/wiki/Supercopa_Argentina e Supercopa_Argentina_2012 a 2025; https://en.wikipedia.org/wiki/Supercopa_Argentina ;
  ESPN https://site.api.espn.com/apis/site/v2/sports/soccer/arg.supercopa/scoreboard?dates=AAAAMMDD (cache em
  data/cache/revisao/ARGCL/espn/).
- Scripts: `revisao/ARGSC/` (trechos.py, partidos_wiki.py, baixar.py, baixar_espn_dias.py) e `revisao/ARGCL/`
  (comparar_espn_dias.py, gera_csv.py).
""",
    "arg-supercopa-internacional": f"""# Revisão: Supercopa Internacional (`arg-supercopa-internacional`)

Data: 23/12/2026 (1ª revisão; prefixo ARGSI). Agente dono: coleta América do Sul. Pacote revisado: commit `f85af3ff`
(`git log --oneline -1 -- data/coleta/arg-supercopa-internacional/pacote`). Ainda fora do banco e do site.

**Resumo.** 4 edições, 4 jogos (2022-2025): campeão, vice, data, placar, pênaltis, prorrogação e local batem com a
Wikipédia es (e 2022 com a ESPN). Achado: 1 baixo (local só na observação). Nenhuma pergunta.

## A. Edições e títulos
- 2022 Racing 2-1 Boca (20/01/2023, Al Ain); 2023 Talleres x River 0-0, prorrogação e pênaltis 3-2 (05/03/2025, Estadio
  General Pablo Rojas, "La Nueva Olla", Assunção); 2024 Vélez 2-0 Estudiantes (08/07/2025, Avellaneda); 2025 Rosario
  Central 3-1 Estudiantes (26/09/2026, Santiago del Estero): 4 de 4 com a es (página de cada edição e palmarés).
- Vice = o outro finalista nas 4. Em 2023 o River era o 1º da tabela e o campeão do Trofeo: jogou o 2º (Talleres), como na es.
- Ano da edição = ano do troféu, com a data real do jogo (2023 jogada em 2025): certo. Nenhuma edição sem jogo.
- Mando: em 2022 a es põe o Racing como local e a RSSSF e a ESPN o Boca (campo neutro): sem efeito.

## B. Classificação
- Campeão 1º e vice 2º nas 4. Ok.

## C. Jogos
- Local certo nas 4, mas só na observação → **ARGSI-001**.
{C}
## D. Gols e artilheiros
- Sem autores (a RSSSF não os traz). Não conferido.

## E. Clubes
{E.format(n=7)}
{F.format(s="arg-supercopa-internacional")}
## Fontes
- https://es.wikipedia.org/wiki/Supercopa_Internacional e Supercopa_Internacional_2022 a 2025; ESPN `arg.supercopa`.
""",
    "arg-trofeo-campeones": f"""# Revisão: Trofeo de Campeones (`arg-trofeo-campeones`)

Data: 23/12/2026 (1ª revisão; prefixo ARGTC). Agente dono: coleta América do Sul. Pacote revisado: commit `b3df63f7`
(`git log --oneline -1 -- data/coleta/arg-trofeo-campeones/pacote`). Ainda fora do banco e do site.

**Resumo.** 8 edições, 9 jogos (2019-2026): os 7 campeões e vices certos, 2020 sem campeão nem vice (D-31), e os 9 jogos
batem com a Wikipédia es; 2019-2025 também com a lista da en e 2026 com a ficha da Liga Profesional. Achados: 5 baixos (o
Boca fora dos participantes de 2020, o "1º colocado" de 2020 na carga, o local na observação, o texto da competição, os
artilheiros de 2026 de fonte única). Nenhuma pergunta.

## A. Edições e títulos
- 2019 Racing 2-0 Tigre (14/12/2019, Mar del Plata); 2021 River 4-0 Colón; 2022 semifinal Tigre 2-3 Racing e final Boca
  1-2 Racing, as duas com prorrogação (2-2 e 1-1 nos 90 min); 2023 River 2-0 Rosario Central; 2024 Estudiantes 3-0 Vélez;
  2025 Estudiantes 2-1 Platense (San Nicolás); 2026 River 4-0 Belgrano (19/12/2026, Kempes): data, placar e local 9 de 9
  com a es; 2021-2025 também com a en; 2026 com a LPF (a coleta usou a es; a LPF é a 2ª fonte).
- 2020: semifinal Banfield 2-3 River (22/02/2023, Kempes) e a final Boca x River "Cancelado" (es); a en diz "not held". Sem
  campeão nem vice no pacote (D-31): certo. Mas o Boca, classificado direto à final, não está entre os participantes
  (num_clubes 2) → **ARGTC-001**; e a classificação põe o River em 1º → **ARGTC-002** (para conferir na carga).
- A es conta a de 2019 (Superliga) como a 1ª edição e a de 2020 como a "II edición": 2019 na mesma competição está certo.
- Ano da edição = ano do troféu: certo (2020 jogada em 2023). Nenhuma edição sem jogo.

## B. Classificação
- Campeão 1º e vice 2º nas 7 com campeão; em 2022, Tigre 3º (semifinal). Ok.

## C. Jogos
- Local: os 9 batem com a es; os 8 da RSSSF ficam só na observação; o de 2026 (Wikipédia) está nas colunas, certo
  ("Estadio Mario Alberto Kempes", "Córdoba": a quebra na última vírgula funcionou) → **ARGTC-003**.
- A ESPN (`arg.supercopa`) não tem o Trofeo.
{C}
## D. Gols e artilheiros
- Só 2026 tem autores (Wikipédia): a ficha da LPF confere os 4 (o texto da mesma página troca Correa por Andrada) →
  **ARGTC-005** (D-75).

## E. Clubes
{E.format(n=11)}
{F.format(s="arg-trofeo-campeones")}- Texto da competição (2025 e 2026 entre Apertura e Clausura) → **ARGTC-004**.

## Fontes
- https://es.wikipedia.org/wiki/Trofeo_de_Campeones_de_la_Liga_Profesional_2020 a 2026 e
  https://es.wikipedia.org/wiki/Trofeo_de_Campeones_de_la_Superliga_Argentina ;
  https://en.wikipedia.org/wiki/Trofeo_de_Campeones_de_la_Liga_Profesional ;
  https://www.ligaprofesional.ar/notas/trofeo-de-campeones/2026/12/19/todo-sobre-el-trofeo-de-campeones-3/ (cache em
  data/cache/revisao/ARGSC/).
""",
    "arg-copa-campeonato": f"""# Revisão: Copa Campeonato de Primera División (`arg-copa-campeonato`)

Data: 23/12/2026 (1ª revisão; prefixo ARGCC). Agente dono: coleta América do Sul. Pacote revisado: commit `f85af3ff`
(`git log --oneline -1 -- data/coleta/arg-copa-campeonato/pacote`). Ainda fora do banco e do site.

**Resumo.** 1 edição, 1 jogo: San Lorenzo 0-1 River Plate (24/05/2014, Juan Gilberto Funes, San Luis; Pezzella), campeão
River e vice San Lorenzo, conferidos com a Wikipédia es e en e com a ESPN. Achados: 2 baixos (o rótulo "2013/14" da edição
e o local sem cidade). Nenhuma pergunta.

## A. Edições e títulos
- Campeão, vice, data, placar e local batem com a es (Copa Campeonato (trofeo), palmarés), a en (Copa Campeonato) e a ESPN
  (cache da arg-1, 24/05/2014). A Superfinal de 2013 (Vélez), que a AFA conta como título de Primera, está na arg-1 e não
  aqui: certo (en: "since this edition the Superfinal was homologated as a domestic cup").
- Ano da edição: as duas Wikipédias chamam a edição de "2014"; o pacote usa "2013/14" com ano_inicio 2013 → **ARGCC-001**.

## B. Classificação
- River 1º, San Lorenzo 2º. Ok.

## C. Jogos
- Local só na observação e sem a cidade ("at Provincial Juan Gilberto Funes") → **ARGCC-002**.
{C}
## D. Gols e artilheiros
- Pezzella (72' na RSSSF, 73' na ESPN): duas fontes, D-75 cumprida.

## E. Clubes
{E.format(n=2)}
{F.format(s="arg-copa-campeonato")}
## Fontes
- https://es.wikipedia.org/wiki/Copa_Campeonato_(trofeo) ; https://en.wikipedia.org/wiki/Copa_Campeonato ; ESPN em
  data/coleta/arg-1/espn/arg1_2014.json.
""",
}

if __name__ == "__main__":
    for s, t in DOCS.items():
        (RAIZ / "docs" / "revisao" / f"{s}.md").write_text(t, encoding="utf-8")
        print("ok", s)
