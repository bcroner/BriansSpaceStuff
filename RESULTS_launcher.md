# Results from model/launcher.py

Booster 3,300 t and ship 1,000 t of propellant. The booster tilts to glide and must stay under 120 kPa.

| case | ship dry t | booster dry t | payload t, both reused | kept for booster landing t |
|---|---|---|---|---|
| everything light | 152 | 341 | 258 | 106 |
| best estimate | 181 | 423 | 191 | 173 |
| ship heavy | 226 | 423 | 140 | 176 |
| everything heavy | 226 | 542 | 93 | 289 |

Best estimate in detail:

- liftoff 5095 t, payload 3.7 %; 259 t if nothing is reused
- stages part at 87 km and 2.61 km/s after 187 s; orbit after 10.2 min
- booster slows by 856 m/s, then peaks at 119 kPa, 5.7 g and 70 kW/m2
- it falls at 198 m/s until 1.4 km up, then lands on five engines
