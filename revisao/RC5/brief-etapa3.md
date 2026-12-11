# Tarefa da revisão (5ª rodada, etapas 2 e 3, 11/12/2026). Subagente <G>

Você ajuda o revisor do projeto Clube Analítico. Hoje é 11/12/2026. Tudo em português.

Projeto: C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico (abaixo, "projeto"; rode tudo da raiz dele).
SCRATCH: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad

## Regras (obrigatórias)
- NÃO corrija nada (dados, código, pacotes, banco, painel, docs). Só leitura e registro.
- NÃO use git para escrever (nada de add, commit, checkout, stash, pull). `git log/show/diff` (só leitura) pode.
  Outros agentes trabalham na mesma pasta: nunca mude de ramo nem mexa em arquivo que não seja seu.
- Pode escrever SOMENTE em: projeto/revisao/RC5/<G>/ (scripts e saídas de texto pequenas, < 500 KB cada),
  SCRATCH/RC5/<G>/ (logs, prints, perfil do Chrome, rascunhos) e nos seus arquivos de saída (abaixo).
- Python: `python` (3.12); `python -I` em scripts que leem páginas baixadas. Windows: abra arquivos com encoding="utf-8".
- Banco SÓ LEITURA: sqlite3.connect("file:db/futebol.db?mode=ro", uri=True).
- Dados do painel: painel/dados/<slug>.js (JSON depois de "window.DADOS_COMP = "). Código do painel: painel/index.html.
  O revisor principal já conferiu: os 100 arquivos de https://clubeanalitico.pages.dev/dados/<slug>.js e o index.html do
  site são iguais aos do GitHub (HEAD c208f36f). Então painel/dados local = site.
- Telas: Chrome sem janela, com o SEU perfil:
  "C:/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --user-data-dir=SCRATCH/RC5/<G>/chrome-perfil --window-size=1400,900 --virtual-time-budget=8000 --screenshot=SCRATCH/RC5/<G>/tela.png "https://clubeanalitico.pages.dev/?c=<slug>#<aba>/<subaba>/<item>"
  (celular: --window-size=420,900). Para ler o texto da tela: --dump-dom no lugar de --screenshot. Olhe os prints com a
  ferramenta de ler imagem.
- Identifique jogos por competição + data + clubes, nunca por partida_id.
- Não reabra decisão do Guilherme sem prova nova (docs/revisao/decisoes-guilherme.md; D-01 a D-74 respondidas, D-38 e
  D-39 em 11/12 com a recomendação 2).

## O que mudou
- As 7 coletas terminaram o plano de 03/12. O revisor reconferiu os PACOTES em 10/12 (commit 6d541579): cada id corrigido
  no pacote tem, no fim de `o_que_a_fonte_diz`, "RECONF 10/12: ... banco/site: falta recarga".
- O agente 1 (banco e painel) refez o banco em 10/12 com todos os pacotes do GitHub até 907e6cd4 e publicou o site
  (bc6a1b39 e c208f36f, 11/12). Desde então nenhuma coleta mudou pacote. Ficam fora do banco: cro-1, civ-1, qat-1, nca-1.
- O agente 1 diz ter feito o plano dele inteiro (docs/revisao/plano-banco-painel.md); o que fez em cada id está em
  docs/revisao/pedidos-painel.md, seções "Resposta do agente 1" de 04/12 a 11/12. Diz que ficam abertos, sem fonte segura:
  escudos de clubes que não foram campeões, Central-RJ (CL-024), River-PI 1979 (SA-017), Comercial-PR, Nacional-GO e
  Santo Antônio-ES (esperam o ogol), escudo do Libertas Viena (404); PY-017 e SP-028 dependem dos pacotes do agente 2.
  Na última rodada dele: 0 erros no testar_telas, varredura com 144 linhas, datas_repetidas com 197.
- Use o git log desde 03/12 (`git log --since=2026-12-03 --stat -- painel db scripts banco *.py`) como PISTA, nunca como prova.

## Saídas
1. SCRATCH/RC5/reconf_<G>.csv — cabeçalho exato `id,situacao_nova,nota`, uma linha para CADA id do seu arquivo de entrada
   (se o seu grupo tiver entrada de ids). situacao_nova: corrigido | aberto | nao-e-erro (este só com decisão D-xx ou prova
   nova). Nota curta, uma linha, com valores concretos; termine com "no ar: sim|não" (o erro aparece hoje no site?).
2. SCRATCH/RC5/novos_<G>.csv — achados novos (pode ficar só com o cabeçalho), cabeçalho exato:
   `id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao`
   id provisório <G>-N01...; situacao "aberto"; `o_que_esta_no_painel` = o que está no site/banco;
   `o_que_a_fonte_diz` = "<prova> | SUGESTÃO: <valor certo>; fonte: <URL ou arquivo>; mexer em: <arquivo e função>";
   gravidade alta|media|baixa; quem_corrige um valor só: coleta-brasil | coleta-europa | coleta-sulamerica |
   coleta-oceania | coleta-concacaf | coleta-asia | coleta-africa | banco-painel.
   Regra: diferença entre pacote e banco/painel (a carga mudou o que o pacote diz) é do banco-painel; erro que já está no
   pacote é da coleta dona, e só vira achado novo se ainda não houver id aberto para ele (procure no docs/revisao/achados.csv).

## Resposta final (curta, em português)
- números (total, corrigido, aberto, nao-e-erro; novos);
- os altos que continuam abertos (id + o que falta) e o que está no ar;
- o que o agente 1 disse ter feito e você NÃO achou no banco/painel/site;
- seu parecer em uma linha.

## Tarefa do seu grupo
<TAREFA>
