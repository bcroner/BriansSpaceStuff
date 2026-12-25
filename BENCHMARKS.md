# Benchmarks

Each row is updated when a design milestone changes it. Everything about our designs is calculated. Starship and Starlink have flown. On 21 and 22 December 2026 [SpaceX caught both Starship stages](https://www.scientificamerican.com/article/spacex-catches-the-entire-starship-on-flight-16-sparking-a-new-era-for-spaceflight/) after delivering satellites.

| Benchmark | Ours | SpaceX | Who leads on paper | Main weakness |
|---|---|---|---|---|
| Payload to low orbit, both stages reused | BSS-H: 184 t (84 to 251 t) | Starship V3: over 100 t (goal) | BSS-H | Mass is estimated, not designed. The heavy case loses |
| Payload per tonne at liftoff | 3.6 % | about 1.9 % | BSS-H | Same |
| Cost to low orbit, 50 flights a rocket | BSS-H: $142 a kg | Starship V3: $101 a kg, same formula | **SpaceX** | Hydrogen, build cost and sea recovery |
| Landed on the Moon from one launch, no refuelling | BSS-H: 29 t (11 if heavy) | Starship V3 with the same stages: 14 t | BSS-H | Starship plans to refuel, and would then land far more |
| Proven in flight | Nothing yet | Both stages caught, 24 Starlink V3 delivered (21 and 22 Dec 2026) | **SpaceX** | |
| Payload share, 6 km/s deep-space burn | BSS-N: 31 % | methane ship: 15 % | BSS-N | No nuclear thermal engine has flown. The methane figure uses simpler, kinder assumptions |
| Mass in Earth orbit for a crew Mars round trip, no lander | BSS-N: 404 to 480 t | methane ship, our estimate: 791 to 1,140 t | BSS-N | Needs hydrogen coolers that have not flown |
| Low-orbit satellite downlink | BSS-L: 1 Tbit/s | Starlink V3: 1 Tbit/s, 10 announced | SpaceX | Theirs is flying |
| Broadband added per launch | BSS-L on BSS-H: 143 Tbit/s (65 if heavy) | Starlink V3 on Starship: 60 Tbit/s planned | BSS-L | Both the rocket and the satellite are paper designs |

BSS-V is left out because its engine has no supporting evidence yet.

## History

| Date | Milestone | Result |
|---|---|---|
| 23 Dec 2026 | Ascent simulation, `model/ascent.py` | BSS-H rises from 129 t to 210 t |
| 23 Dec 2026 | Part-by-part masses, `model/ship_mass.py` | Ship 160 to 169 t, booster 420 to 431 t. BSS-H settles at 195 t |
| 24 Dec 2026 | Booster descent, `model/descent.py` | Old design failed: air pressure of 200 to 470 kPa. Fixed by gliding and moving 200 t of propellant to the ship |
| 24 Dec 2026 | Whole flight, `model/launcher.py` | BSS-H at 193 t with a booster that lands |
| 24 Dec 2026 | Tank strength, `model/structure.py` | 108 t against 113 t allowed |
| 24 Dec 2026 | Nuclear ship masses, `model/nuclear_ship.py` | Share falls from 37 % to 31 %. Only 7 t left for cargo, one way |
| 24 Dec 2026 | Mars round trip, `model/mars_trip.py` | BSS-N can go and return in 4 to 6 launches |
| 24 Dec 2026 | Thrust frame and steering, `model/booster_frame.py` | 71 t against 81 t allowed. 1.6 degrees of engine tilt in a strong gust |
| 24 Dec 2026 | Satellite packing, `model/packing.py` | 150 BSS-L fit in one launch |
| 24 Dec 2026 | Engine power balance, `model/engine_cycle.py` | 27 MPa does not work. Engine cut to 22 MPa, BSS-H 193 to 191 t |
| 24 Dec 2026 | Engine failures, `model/engine_out.py` | Loads up to 160 t keep both landings after losing one booster and one ship engine |
| 24 Dec 2026 | Landers, `model/mars_lander.py` | Whole Mars mission in 8 to 11 launches |
| 24 Dec 2026 | Cold storage, `model/cold_storage.py` | No hydrogen lost with 16 kW a module |
| 24 Dec 2026 | Sloshing, `model/sloshing.py` | 14 t of baffles, inside the 18 t set aside |
| 24 Dec 2026 | Booster heating, `model/booster_heating.py` | No tiles needed. Titanium fins ruled out |
| 24 Dec 2026 | Launch pad, `model/launch_pad.py` | 45 GWh to make the hydrogen for one launch |
| 24 Dec 2026 | Cost, `model/cost.py` | BSS-H loses: $136 a kg against $101 |
| 24 Dec 2026 | Loaded return, `model/loaded_return.py` | Ship can bring 50 t home. Not a full load |
| 24 Dec 2026 | Geostationary satellite, `model/geo_satellite.py` | BSS-G at 5,087 kg, inside 6,000 |
| 24 Dec 2026 | Pad catch and steel tanks, `model/catch.py` | Both rejected: they lose more payload than they save |
| 24 Dec 2026 | Five landing engines on the ship | Loads up to about 165 t can come home. BSS-H 191 to 184 t |
| 24 Dec 2026 | Cost paths, `model/cost_down.py` | Cheaper than Starship in 12 % of cases |
| 24 Dec 2026 | Beyond low orbit, `model/beyond_orbit.py` | 35 t landed on the Moon in one launch |
| 24 Dec 2026 | Crew escape, `model/crew_escape.py` | Capsule outruns the fireball. Blast wave not checked |
| 24 Dec 2026 | Blast check, `model/crew_blast.py` | Capsule needs about 2 s of warning. BSS-H is cargo only for now |
| 24 Dec 2026 | Moon lander, `model/moon_lander.py` | 29 t landed, not 35 t |
| 24 Dec 2026 | Vibration, `model/vibration.py` | Oxygen pipes would have shaken the rocket apart. Fixed with gas cushions |
| 24 Dec 2026 | Moon base, `model/moon_base.py` | Home, power and ice plant for four in four landings |
| 24 Dec 2026 | Baffles, `model/baffles.py` | Twice the damping for less mass: 12.6 t, not 14 |
| 24 Dec 2026 | Bending, `model/bending.py` | Hydrogen tank wall was 19 % too weak in a gust. Fixed with 4 bar of gas |
| 24 Dec 2026 | Warning time, `model/warning_time.py` | About half of explosions come too fast to escape. 356 clean launches before crews |
| 23 Dec 2026 | Broadband satellite sized, `model/broadband.py` | BSS-L reaches 1 Tbit/s at about 1,150 kg |

**Why the launcher figure rose.** The first estimate charged BSS-H the same total climb losses as Delta IV Medium. That rocket has a very weak upper stage, so it loses far more to gravity than BSS-H would. The simulation flies each rocket with its own thrust. It overshoots both check rockets by about 10 %, so BSS-H pays a 368 m/s penalty, which is the larger of the two errors.
