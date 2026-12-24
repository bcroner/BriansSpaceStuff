# Results from model/crew_blast.py

The capsule is assumed to take 50 kPa of blast from behind. Warning is how long the motors fire before the explosion.

| moment | propellant t | counted as TNT t | warning s | blast meets capsule at m | blast kPa | survives |
|---|---|---|---|---|---|---|
| on the pad | 4300 | 602 | 0 | 45 | 5723 | no |
| on the pad | 4300 | 602 | 0.5 | 56 | 3090 | no |
| on the pad | 4300 | 602 | 1 | 90 | 896 | no |
| on the pad | 4300 | 602 | 1.5 | 146 | 275 | no |
| on the pad | 4300 | 602 | 2 | 223 | 108 | no |
| on the pad | 4300 | 602 | 3 | 442 | 31 | yes |
| peak air pressure | 2900 | 406 | 0 | 45 | 3584 | no |
| peak air pressure | 2900 | 406 | 0.5 | 53 | 2212 | no |
| peak air pressure | 2900 | 406 | 1 | 78 | 769 | no |
| peak air pressure | 2900 | 406 | 1.5 | 118 | 249 | no |
| peak air pressure | 2900 | 406 | 2 | 175 | 93 | no |
| peak air pressure | 2900 | 406 | 3 | 337 | 21 | yes |
| just before staging | 1200 | 168 | 0 | 45 | 1296 | no |
| just before staging | 1200 | 168 | 0.5 | 56 | 662 | no |
| just before staging | 1200 | 168 | 1 | 90 | 162 | no |
| just before staging | 1200 | 168 | 1.5 | 147 | 38 | yes |
| just before staging | 1200 | 168 | 2 | 227 | 10 | yes |
| just before staging | 1200 | 168 | 3 | 461 | 1 | yes |

## Stronger motors

| motor push | pad, least warning s | peak air pressure s | staging s | capsule with motors t |
|---|---|---|---|---|
| 9 g for 4.0 s | 2.6 | 2.4 | 1.5 | 16 |
| 12 g for 3.5 s | 2.2 | 2.0 | 1.3 | 16 |
| 15 g for 3.0 s | 2.0 | 1.8 | 1.1 | 17 |

## Debris

| capsule distance m | chance that any of 10,000 pieces hits it |
|---|---|
| 200 | 30 % |
| 500 | 6 % |
| 1000 | 1 % |

Pieces are assumed to fly evenly in all directions. The nose may see fewer, or more if the ship bursts forwards.
