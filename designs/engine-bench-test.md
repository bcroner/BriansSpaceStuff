# Bench test for the Dark Matter Vectoring Engine

![Both test stages](../drawings/bench-test.png)

The engine uses strong, low-frequency magnetic waves, starting at 20 kHz. It uses no microwaves.

| | Stage 1 | Stage 2 |
|---|---|---|
| Battery power | 1 kW for 10 seconds | 10 kW for 10 seconds |
| Where | A bench, in air | A vacuum chamber |
| Instrument | Scale reading to 0.1 g | Hanging-wire thrust balance |
| Smallest push it can claim | 0.005 N per kW | 0.00000008 N per kW |
| Cost (rough guess, no quotes taken) | $3,000 to $8,000 | $80,000 to $200,000, or a university partner |

BSS-V needs about 0.1 N per kW, so stage 1 can settle that design with a wide margin.

## How a 20 kHz engine works

A free 20 kHz wave is 15 km long, far too big to launch from a small antenna. So the engine makes its own moving wave. Twelve coils in a row fire one after another, and the magnetic field slides along them. Linear motors that drive trains use the same trick.

- The coils are 33 mm apart, which makes a wave 200 mm long.
- At 20 kHz it slides along at 4 km/s.
- Reversing the firing order sends it the other way.
- Each coil is split into four segments. Uneven currents tilt the wave, which is the "vectoring" part.

**The wave's speed limits the push.** The best any moving wave can do is one newton for each watt divided by its speed in metres per second. At 4 km/s that is 0.25 N per kW. A slower wave pushes harder, but it cannot push a craft that is already moving faster than the wave.

**Do the [open test](open-bench-test.md) first.** It uses the same plates to push on things known to respond, which proves the drive and the scale.

## The test engine

| | |
|---|---|
| Coils | 12 flat copper plates, each 120 mm across with a 40 mm centre hole |
| Each plate | Cut into a 20-turn spiral, four 0.5 mm layers, 0.15 kg of copper |
| Current and voltage | 25 A and about 104 V in each plate |
| Peak field in one plate | about 12 millitesla |
| Heat lost in the plates | about 320 W, allowing half as much again for current crowding |
| Left for pushing | about 580 W of each 1,000 W |
| Can | Sealed aluminium, 3 mm thick, with a ferrite liner |
| Mass | about 15 kg with battery |

The plates sit face-on to the direction of push, and dark matter streams straight through them. They must be spirals, not uncut discs: a 20 kHz field fades by 63 % in half a millimetre of copper, so an uncut disc would block the wave from its neighbours.

The battery and electronics ride inside the can, so no cable touches it. Commands go by infrared light.

**The dummy run is a standing wave.** The same coils carry the same current, but are timed so that the wave wobbles in place. Heat and field strength match a real run, and nothing travels.

## Stage 1: one kilowatt on a scale

| Push | Scale change |
|---|---|
| 0.1 N per kW (needed by BSS-V) | 10.2 g |
| 0.01 N per kW | 1.0 g |
| 0.005 N per kW (pass mark) | 0.5 g |

**Parts**

| Part | Quantity |
|---|---|
| Flat spiral copper plate, 20 turns, 120 mm, four layers, in four segments | 12 |
| Thin insulating sheet between layers | 1 set |
| Film capacitors to tune each coil to 20 kHz, rated 630 V AC or more | 12 sets |
| Transistor bridge driver, 20 kHz | 12 |
| Microcontroller that sets the timing of all 12 | 1 |
| Battery, 48 V, able to give 1 kW for 10 seconds, with fuse and cutoff | 1 |
| Aluminium can with bolted lid, ferrite liner, plastic coil former | 1 |
| Infrared receiver, temperature sensors, power meter | 1 set |
| Scale, 30 kg by 0.1 g, with data output | 1 |
| Wooden stand, 0.4 m tall, to keep the engine away from the scale | 1 |
| Draft shield | 1 |
| Magnetic field meter covering 20 kHz | 1 |

**Steps**

1. Check the scale with a 0.5 g weight, ten times running.
2. Run at low power and measure the field outside the can. Fix leaks before going higher.
3. Check that the scale's own electronics ignore the engine: run it beside the scale, not on it. The reading must not move.
4. Put the engine on the stand. Run for 10 seconds, then rest for five minutes.
5. Do 20 runs each of: wave up, wave down, standing wave. A computer picks the order and hides it until the end.
6. Lay the engine on its side and repeat. The scale should show no change.

**Pass:** wave up and wave down differ from the standing wave by at least 0.5 g, wave up reading heavier and wave down lighter, and the sideways runs show nothing.

**The battery is a second witness.** Real pushing takes power. At 0.1 N the engine must use at least 400 W beyond the heat in its coils and drivers. If the scale moves and that power is not there, suspect the measurement.

**If it fails,** the engine as built pushes less than 0.005 N per kW, about a twentieth of what BSS-V needs.

## Stage 2: ten kilowatts in vacuum

The same coil layout, built for higher current, hangs at one end of a 1 m beam with an equal weight at the other. A steel wire holds the beam, and a sideways push twists it.

| | |
|---|---|
| Load on the wire | 80 kg at 308 MPa. Music wire holds several times that |
| Movement for 1 micronewton | 3.1 micrometres if held steady, 2.0 for a 10 s run |
| Warming in each run | about 4 °C |
| Design noise | 1 micronewton per run |

**Parts**

| Part | Quantity |
|---|---|
| Vacuum chamber, about 1.5 m across, reaching 0.0001 Pa | rented or shared |
| Beam, wire, clamps, and a catch in case the wire breaks | 1 set |
| Laser displacement sensor, better than 0.1 micrometre | 2 |
| Feedback coil, calibrated with known weights | 1 |
| Coil stack and drivers for 10 kW | 1 |
| 400 V battery, 27 A, in a pressure-tight can | 1 |
| Magnetic shield and field sensor | 1 |
| Turntable for facing the engine four ways | 1 |

**False thrusts to beat**

| Source | Uncontrolled, micronewtons | Controlled | How |
|---|---|---|---|
| The wave pushing on the chamber's metal | 130 | 0.01 | Aluminium can around the engine |
| Earth's magnetic field on battery wiring | 26 | 0.005 | Twisted pairs, magnetic shield |
| Leftover gas on warm walls | 25 | 0.13 | Pump to 0.0001 Pa |
| Parts shifting as they warm | 0.8 | 0.04 | Careful levelling |
| Uneven heat glow | 0.03 | 0.02 | Even black coating |

The first line matters most. A moving magnetic wave pushes on any metal nearby, just as a linear motor does. That is real force on the wrong thing.

**Steps**

1. Prove the balance by applying a known 1 micronewton push with the feedback coil.
2. Do 40 runs forward, 40 reversed and 40 standing, in hidden random order.
3. Repeat facing four directions. Real thrust turns with the engine.
4. Repeat at three gas pressures. Real thrust does not fade as gas is removed.
5. Move a metal plate near the can. The reading must not change.

**Pass:** at least 0.8 micronewtons at 10 kW, reversing with the wave, absent when it stands still and turning with the engine. Then a second laboratory repeats it.

## What the model predicts

**Prediction, recorded 23 December 2026:** in the BDECAD model, the dark matter this engine pushes on passes freely through any metal, including the can and the coil plates. The sealed test is therefore a fair test of the engine. The can is not a valid excuse for a zero result.

Two things follow that the model still has to explain:

1. **Grip.** The dark matter must ignore the atoms in metal yet be caught by a magnetic wave of about 12 millitesla.
2. **Two kinds.** Electrons also count as dark matter in the model, but 3 mm of aluminium stops ordinary electrons. The kind that passes through metal must be a different kind.

## How much dark matter the push needs

A wave can only throw what is there. At most, thrust is density times plate area times wave speed squared.

| Case | Least density, kg per cubic metre |
|---|---|
| Stage 1 pass mark | 0.00000003 |
| Stage 1 at the level BSS-V needs | 0.0000005 |
| BSS-V starting out, 5 m plates | 0.007 |
| BSS-VA in cruise, 2 m plates | 0.06 |

For scale, air at sea level is 1.2. The usual astronomers' figure for their own dark matter near Earth is about 0.0000000000000000000007. **The hardest number to get past:** planets would drift off their predicted paths if much unseen matter lay between them. [Tracking of planets and spacecraft](https://arxiv.org/pdf/1308.6416) limits it near Earth's orbit to 0.00000000000000014 kg per cubic metre. The stage 1 pass mark needs about 200 million times more than that. The model must say why this matter would not show up in the planets' motion, for example by having no ordinary gravity.

The model needs to supply a density at least as large as the table, or the engine cannot reach that push however strong its grip.

## Safety

- **High voltage:** the tuned coils carry about 104 V in stage 1 and more in stage 2, enough to kill. Capacitors stay charged after power is off. Fit bleed resistors, and cut the power when the lid opens.
- **Magnetic field:** low frequency does not make it harmless. At 20 kHz, strong fields can trigger nerves and heat rings, tools and other metal. The [ICNIRP 2010 limits](https://neuron.yale.edu/ftp/ted/tmp/ICNIRP2010.pdf) are 27 microtesla for the public and 100 for workers. The estimate at 0.4 m is about 8 bare and 0.1 through the can. Measure it.
- **Pacemakers and implants** can be disturbed below those limits. Anyone with one stays out of the room.
- **Hearing:** 20 kHz is at the edge of hearing. Coils can whine loudly without seeming to, so wear ear protection.
- **Stage 2** needs a trained lab.

## Rules fixed before the first run

The stage 1 rules are in [stage-1-test-plan.md](stage-1-test-plan.md). They are committed before any testing, so the date stamp shows they came first.

The numbers come from `model/bench_test.py`, with output in [RESULTS_bench-test.md](../RESULTS_bench-test.md).
