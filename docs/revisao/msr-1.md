# Revisão: Campeonato Montserratense (`msr-1`)

Data: 24/12/2026 (1ª revisão). Grupo MSR1. Pacote revisado: `d7f51b4d` (22/12, "Campeonato Montserratense (msr-1), 9
edições"). **Não está no banco local nem no site.**

**Resumo.** É uma liga de dado mínimo: 9 edições e 3 jogos. Os 8 títulos e a 1996/97 abandonada batem com a Wikipédia en, mas
ela cita a RSSSF: não existe 2ª fonte independente. Há 2 achados: 1 baixo (os artilheiros, de uma fonte só) e 1 `nao-e-erro`.

## Pacote
- 9 edições, 3 jogos, 7 clubes, 2 artilheiros e 16 linhas de classificação: os números da ficha.
- Teste de carga: `msr-1: 9 edições, 3 jogos, 7 clubes novos -> OK`.
- Varredura (`revisao/MSR1/varredura.txt`): só os 8 casos do recado (edições só com o campeão; 1996/97 sem classificação).
- As tabelas de 2000 e 2001 fecham nos pontos.

## A. Edições e títulos (MSR1-002, `nao-e-erro`)
- Wikipédia en: 9 de 9 iguais ("abandoned" em 1996–97). As listas da en citam a RSSSF. A outra fonte que a en usa, keltia.ch,
  é de escudos.
- 1996/97 está sem campeão e sem vice (D-31).

## D. Artilheiros
- **MSR1-001** (baixa): os dois artilheiros vêm só da RSSSF. A Wikipédia en repete os mesmos dois e cita as mesmas páginas.
  Pela D-75, precisam de outra fonte.
  - 2001: Ottley Laborde, 21 gols (montserrat01);
  - 2002/03: Ottley Laborde, 8 gols (montserrat02).

## E. Clubes
- Police (1974) x Royal Montserrat Police Force: não achei fonte nova. Ficam separados, como a RSSSF conta.
- O homônimo leva "(Montserrat)": Police (Montserrat).
- País novo MSR, sem bandeira (é do agente 1).

## O que não deu
- A 2ª fonte dos campeões, que seria a MFA ou o Montserrat Reporter da época. Na busca pela Wikipédia não apareceu nada.

## F. Painel
- Não se aplica. O recado sugere não mostrar a liga antes de ter mais dado; a decisão é do Guilherme.

## Fontes
- RSSSF: https://www.rsssf.org/tablesm/montserratchamp.html
- Wikipédia en: https://en.wikipedia.org/wiki/Montserrat_Championship (cache em `data/cache/revisao/MSR1/`).
