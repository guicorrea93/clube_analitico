#!/bin/sh
# baixa temporadas do transfermarkt para a amostra (usa o cache)
for a in 1995 2005 2015 2024; do
  python -I revisao/EUB/baixar.py "https://www.transfermarkt.com/super-lig/gesamtspielplan/wettbewerb/TR1/saison_id/$a"
  python -I revisao/EUB/baixar.py "https://www.transfermarkt.com/super-league-1/gesamtspielplan/wettbewerb/GR1/saison_id/$a"
  python -I revisao/EUB/baixar.py "https://www.transfermarkt.com/protathlima-cyta/gesamtspielplan/wettbewerb/ZYP1/saison_id/$a"
done
