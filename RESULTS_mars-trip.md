# Results from model/mars_trip.py

## Launch windows, legs of 210 days or less

| leave Earth | days out | days at Mars | days home | leave Earth km/s | stop at Mars | leave Mars | capsule entry km/s |
|---|---|---|---|---|---|---|---|
| Jun 2035 | 200 | 540 | 200 | 3.64 | 0.90 | 1.54 | 11.7 |
| Sep 2037 | 210 | 498 | 210 | 4.00 | 0.97 | 1.51 | 12.1 |
| Oct 2039 | 210 | 480 | 210 | 4.15 | 1.42 | 1.41 | 13.0 |
| Nov 2041 | 210 | 480 | 210 | 4.18 | 1.74 | 1.29 | 13.0 |
| Dec 2043 | 210 | 486 | 210 | 3.96 | 1.88 | 1.05 | 12.8 |

## Crew ship

Each burn empties its own tank, which is then dropped.

| case | hydrogen t: leave Earth, stop, leave Mars | mass in Earth orbit t | hydrogen modules | launches |
|---|---|---|---|---|
| easiest window, no magnet | 145, 24, 34 | 404 | 3 | 4 |
| hardest window, no magnet | 191, 48, 28 | 480 | 4 | 5 |
| easiest window, 38 t magnet | 185, 31, 44 | 517 | 4 | 6 |
| hardest window, 38 t magnet | 245, 62, 36 | 614 | 4 | 6 |

- crew ship without hydrogen: 153 t, or 199 t with the magnet
- one hydrogen module: 145 t of hydrogen, 29 t of tank, 2150 m3, 12.5 m wide and 22 m long. It fits BSS-H's 24 m bay and 184 t limit
- engine burn time, whole trip: 153 min

## The same trip with methane and oxygen (380 s, tanks 5 % of propellant, engines 1 %)

- easiest window, no magnet: 791 t in Earth orbit, against 404 t for BSS-N
- hardest window, no magnet: 1140 t in Earth orbit, against 480 t for BSS-N
