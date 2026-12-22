# Satellites

| Orbit | Altitude | Time per lap | Shortest round trip | Seen by one satellite |
|---|---|---|---|---|
| Low (BSS-L) | 550 km | 1.59 h | 7 ms | 1.7 % of Earth |
| Polar (BSS-P) | 600 km | 1.61 h | 8 ms | 1.9 % |
| Medium (BSS-M) | 8,062 km | 4.80 h | 108 ms | 20.8 % |
| Geostationary (BSS-G) | 35,786 km | 23.93 h | 477 ms | 34.1 % |

Round trip means ground to satellite to ground and back again, at the speed of light, with the satellite overhead. Coverage assumes it is at least 10° above the horizon.

## BSS-G: geostationary communications

- **Mass:** 6,000 kg in transfer orbit, with a 20-year life.
- **Propulsion:** electric. It uses 553 kg to climb, against 2,619 kg with chemical thrusters, but needs about 69 days of thrusting. Another 299 kg holds position for 20 years.
- **Payload:** 300 beams through 5 m antennas, each about 131 km wide, for about 550 Gbit/s in total. The radio amplifiers need about 17 kW.
- **Service port:** a standard refuelling and docking fixture, so it need not be retired when propellant runs out.
- **Best for:** broadcast, backup links, ships, aircraft and remote regions.

Three of these reach everywhere except the polar regions. The delay is about half a second, so Starlink stays better for calls and games.

## BSS-L: low-orbit broadband

- **Mass:** 1,500 kg. About 28 kg of argon covers 10 years and disposal.
- **Reference to beat:** Starlink V3 at 1 Tbit/s down per satellite. SpaceX has also announced a 10 Tbit/s generation.
- **Our lead would be openness:** published laser-link and docking standards, so satellites from many builders can join one network.
- **Not done:** the radio payload is not sized yet, so no speed is claimed.

## BSS-P: polar imaging

It passes over nearly the whole Earth as the planet turns below, crossing each place at the same local time. A 1 m telescope resolves 0.37 m at best. Uses include crops, fires, floods and ice.

## BSS-M: medium-orbit relay

About eight around the equator can link low satellites to the ground. The delay is under a quarter of geostationary. This orbit has more radiation, so electronics need extra shielding.

## Rules for every satellite

1. Enough propellant is reserved for disposal. Low satellites burn up, and geostationary ones move to a graveyard orbit.
2. Tanks and batteries are emptied at end of life so they cannot burst.
3. Dark, non-reflective surfaces face Earth to protect astronomy.
4. Radio frequencies and orbital slots need licensing before launch.
