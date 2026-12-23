# Bench test for the Dark Matter Vectoring Engine

![Both test stages](../drawings/bench-test.png)

The test has two stages. Stage 1 is cheap and answers the question for BSS-V and BSS-VA as they are now sized. Stage 2 is only worth its cost if stage 1 shows something, or to search for a much weaker push.

| | Stage 1 | Stage 2 |
|---|---|---|
| Radio power | 10 W | 1,000 W |
| Where | A bench, in air | A vacuum chamber |
| Instrument | Lab scale reading to 0.01 g | Hanging-wire thrust balance |
| Smallest push it can claim | 0.05 N per kW | 0.00000025 N per kW |
| Cost (rough guess, no quotes taken) | $1,500 to $3,000 | $60,000 to $150,000, or a university partner |

## The test engine

- An aluminium tube, 90 mm inside and about 350 mm long, sealed at both ends.
- 12 small antennas in three rings of four. The rings are 50.6 mm apart, a quarter of the wavelength inside the tube.
- All 12 run at 2.45 GHz from one source. Each has its own timing control.
- Firing each ring a quarter-cycle after the last sends the wave one way. Reversing the order sends it back.
- Radio-absorbing blocks at both ends stop the wave from bouncing.
- A switch sends the same power into a plain resistor inside the same can. This is the **dummy load**: same heat, same current, no wave.
- The battery rides inside the can, so no cable touches it. Commands go by infrared light through a small shielded window.

Four antennas per ring also let the wave be tilted, which is the "vectoring" part.

## Stage 1: ten watts on a scale

| Push | Scale change at 10 W |
|---|---|
| 3 N per kW (needed by BSS-VA) | 3.06 g |
| 0.1 N per kW (needed by BSS-V) | 0.10 g |
| 0.05 N per kW (pass mark) | 0.05 g |

**Parts**

| Part | Quantity |
|---|---|
| Aluminium tube, 90 mm bore, with two bolted and gasketed ends | 1 |
| 2.45 GHz signal source | 1 |
| 16-way splitter, 4 outputs terminated | 1 |
| Digital phase shifter | 12 |
| 1 W amplifier module | 12 |
| Short probe antenna with connector | 12 |
| Absorber block, 90 mm | 2 |
| 10 W resistor load and radio switch | 1 |
| Microcontroller, temperature sensor, infrared receiver | 1 |
| Lithium iron phosphate battery with fuse, 50 W or more | 1 |
| Scale, 5 kg by 0.01 g, with data output | 1 |
| Draft shield and a heavy, level table | 1 |
| 2.45 GHz leakage meter | 1 |

**Steps**

1. Check the scale with a 0.05 g weight. It must read correctly ten times running.
2. Check for radio leakage. Tape any seam that leaks.
3. Stand the engine on the scale in the draft shield. Wait until the reading holds within 0.01 g for five minutes.
4. Run for 20 seconds, then rest for five minutes.
5. Do 20 runs each of: wave up, wave down, dummy load. A computer picks the order and hides it until the end.
6. Lay the engine on its side and repeat. The scale should then show no change.

**Pass:** wave up and wave down differ from the dummy load by at least 0.05 g in opposite directions, and the sideways runs show nothing.

**If it fails,** the engine as built pushes less than about 0.05 N per kW. BSS-VA cannot fly, and BSS-V's travel times no longer hold.

## Stage 2: one kilowatt in vacuum

The engine hangs at one end of a 1 m beam, with an equal weight at the other. A steel wire 1.6 mm thick and 1 m long holds the beam. A sideways push twists the wire.

| | |
|---|---|
| Load on the wire | 60 kg, at 293 MPa. Music wire holds several times that |
| Movement for 1 micronewton | 4.9 micrometres at the beam end |
| Swing period | 108 s, held still by a small feedback coil |
| Run length | 60 s, warming the engine by about 4.5 °C |
| Runs a day | 12, so it cools between runs |
| Design noise | 0.3 micronewtons per run |

**Parts**

| Part | Quantity |
|---|---|
| Vacuum chamber, about 1.5 m across, reaching 0.0001 Pa | rented or shared |
| Beam, wire, clamps, and a catch in case the wire breaks | 1 set |
| Laser displacement sensor, better than 0.1 micrometre | 2 |
| Feedback coil and magnet, calibrated with known weights | 1 |
| Solid-state 2.45 GHz amplifiers, 1 kW in total | 12 channels |
| 48 V battery, 40 A, in a pressure-tight can | 1 |
| Magnetic shield around the engine, plus a field sensor | 1 |
| Turntable for facing the engine four ways | 1 |
| Cooled absorber for the open-end check | 1 |

**False thrusts to beat**

| Source | Uncontrolled, micronewtons | Controlled | How |
|---|---|---|---|
| Earth's magnetic field on the wiring | 38 | 0.01 | Twisted pairs, magnetic shield |
| Leftover gas on warm walls | 8.5 | 0.04 | Pump to 0.0001 Pa |
| Parts shifting as they warm | 0.6 | 0.03 | Level carefully, low-expansion mounts |
| Leaking gas | 0.5 | 0.001 | Helium leak check |
| Uneven heat glow | 0.012 | 0.006 | Even black coating |

The first line is more than ten times the push of light. It is the kind of error that fooled earlier tests of similar engines.

**Steps**

1. **Prove the balance.** Open one end so the wave escapes into the cooled absorber. The balance must read about 3.3 micronewtons at 1 kW, the known push of light. If it cannot, stop and fix it.
2. **Seal the engine.** Light now stays inside, so known physics predicts zero.
3. Do 40 runs forward, 40 reversed and 40 with the dummy load, in hidden random order.
4. Repeat with the engine facing four directions. Real thrust turns with the engine. A magnetic error follows the Earth instead.
5. Repeat at three gas pressures. Real thrust does not fade as the gas is removed.

**Pass:** at least 0.25 micronewtons at 1 kW, reversing with the wave, absent with the dummy load, turning with the engine and unchanged by pressure. Then a second laboratory repeats it.

## One question the sealed can raises

The can keeps gas out of the result, but it also keeps out loose charged particles. In the BDECAD model those count as dark matter. So a sealed test only finds dark matter that passes through metal.

If the model says the engine needs the loose charged kind, test it unsealed in stage 2 with a measured plasma around it. That version is expected to push, as plasma thrusters do. The claim would then be tested by checking whether it pushes **more** than the measured plasma can explain.

**Decide which kind the model predicts before running anything.**

## Safety

- 2.45 GHz waves burn, and eyes are most at risk. The power must cut off if an end cap opens. Never run stage 1 open.
- Keep leakage below 5 mW per square centimetre at 5 cm, the US limit for microwave ovens, and aim far lower.
- Lithium batteries need a fuse and a fire-safe place to charge.
- Stage 2 has serious hazards from the vacuum chamber, high current and 1 kW of microwaves. It needs a trained lab.

## Fix these before the first run

Write down the pass marks, number of runs and which runs may be discarded, then commit that file to this repository. The date stamp shows that the rules came first.

The numbers come from `model/bench_test.py`, with output in [RESULTS_bench-test.md](../RESULTS_bench-test.md).
