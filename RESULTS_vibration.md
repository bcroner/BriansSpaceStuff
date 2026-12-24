# Results from model/vibration.py

## Lengthwise shaking and the oxygen pipes

| propellant left | rocket's lengthwise beat Hz |
|---|---|
| 100 % | 6.8 |
| 60 % | 7.8 |
| 30 % | 9.0 |
| 10 % | 10.1 |

- sound travels at 516 m/s in the oxygen pipes, so they surge at 2.7, 8.1, 13.4 Hz
- pipe surges inside the rocket's range: 8.1 Hz. This can feed on itself and tear a rocket apart
- fix: a gas cushion of 150 litres at the foot of each of the four pipes moves the surge down to 1 Hz

## Noise at liftoff

- sound power about 658 MW; 160 dB at the payload bay with no water, about 150 with a water deluge and the bay's height off to the side
- inside the bay, about 135 dB. Satellites are commonly tested to around 140

## Sloshing and steering together, at peak air pressure

Steering is a plain hold-straight rule. Below zero means the swaying grows.

| tank order | steering beat Hz | no baffles | baffles (1.4 % damping) | baffles twice as good |
|---|---|---|---|---|
| oxygen on top | 0.08 | +0.1 % | +1.5 % | +3.0 % |
| oxygen on top | 0.12 | +0.1 % | +1.5 % | +3.0 % |
| oxygen on top | 0.20 | +0.0 % | +1.4 % | +2.9 % |
| oxygen at the bottom | 0.08 | +2.4 % | +3.9 % | +5.5 % |
| oxygen at the bottom | 0.12 | +3.6 % | +5.1 % | +6.7 % |
| oxygen at the bottom | 0.20 | +6.1 % | +7.6 % | +9.2 % |

- the oxygen swings at 0.35 Hz
