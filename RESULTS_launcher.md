# Results from model/launcher.py

Booster 3,300 t and ship 1,000 t of propellant. The booster tilts to glide and must stay under 120 kPa.

| case | ship dry t | booster dry t | payload t, both reused | kept for booster landing t |
|---|---|---|---|---|
| everything light | 152 | 341 | 262 | 106 |
| best estimate | 181 | 423 | 193 | 177 |
| ship heavy | 226 | 423 | 142 | 181 |
| everything heavy | 226 | 542 | 96 | 291 |

Best estimate in detail:

- liftoff 5097 t, payload 3.8 %; 263 t if nothing is reused
- stages part at 88 km and 2.62 km/s after 189 s; orbit after 10.2 min
- booster slows by 871 m/s, then peaks at 120 kPa, 5.7 g and 70 kW/m2
- it falls at 198 m/s until 1.4 km up, then lands on five engines
