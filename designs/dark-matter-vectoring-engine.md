# BSS-V and BSS-VA: Dark Matter Vectoring Engine craft

![BSS-V and BSS-VA](../drawings/bss-v.png)

> **Assumption:** this design takes the engine as working, with a push of 3 newtons per kilowatt. No test has shown that. Everything below depends on it, and the last section says how to check it.

## The engine

Dark matter here has the meaning used in the BDECAD model: any body smaller than a hydrogen atom. Astronomers use the words for something else.

The engine makes a strong, low-frequency magnetic wave that slides along a row of coils. The wave throws those bodies one way and the craft is pushed the other. It carries no propellant. In the model, dark matter passes straight through metal, so it streams through the coil plates and the hull. It uses no microwaves, so nobody on board is near a microwave source.

| | |
|---|---|
| Input | Electricity only |
| Coils | 12 flat spiral plates in a row, face-on to the direction of push, making a wave 1.6 m long, each split into four segments |
| Frequency | 0.2 to 20 kHz, rising with speed |
| Steering | Uneven currents in the four segments tilt the wave. No moving nozzle |
| Reverse | The wave runs the other way, so the craft brakes without turning round |
| Assumed push at low speed | 3 N per kW |
| Assumed efficiency | 70 % of electrical power becomes motion |

Even a working engine cannot give out more energy than it takes in. Thrust therefore falls as speed rises. The wave must also move faster than the craft, so the frequency climbs with speed:

| | Craft speed | Frequency | Best push |
|---|---|---|---|
| Aircraft cruise | 0.23 km/s | 0.2 kHz | 3.0 N per kW |
| Ship at 5 km/s | 5 km/s | 4.5 kHz | 0.14 N per kW |
| Ship at Mars-trip top speed | 22 km/s | 20 kHz | 0.03 N per kW |

So 20 kHz suits the ship at high speed. The aircraft needs about 0.2 kHz.

## Protecting the people on board

Low frequency is safer than microwaves for heating the body, but strong fields at 0.2 to 20 kHz can trigger nerves, heat metal and disturb pacemakers. On BSS-V the crew sits at the far end of the ship. On BSS-VA the cabin needs a shield, and thin aluminium does little at 0.2 kHz, so it must be magnetic steel. Its weight is not yet counted. The public limit from 3 kHz up is 27 microtesla.

## BSS-V: spacecraft

| | |
|---|---|
| Power | 5 MW electric, from a small fast reactor |
| Fuel | About 80 % uranium-238, just under 20 % uranium-235 to sustain the reaction |
| Reactor, power conversion and radiators | 50 t (10 kg per kW, a target nobody has reached in space) |
| Engine | 5 t |
| Structure, debris shield, radiation magnet | 15 t |
| Payload with crew quarters | 40 t |
| Total | 110 t, within BSS-H's 129 t |
| Starting thrust | 15 kN |

BSS-H carries it to orbit with the reactor off. The reactor starts for the first time in a high orbit.

| Trip | Days | Top speed |
|---|---|---|
| Moon | 2.5 | 2.6 km/s |
| Mars, close approach (60 million km) | 73 | 14 km/s |
| Mars, average distance (225 million km) | 177 | 22 km/s |
| Jupiter, average distance | 406 | 33 km/s |

These are straight lines with gravity ignored, speeding up for half the time and braking for the rest. The usual low-energy trip to Mars takes about 260 days. The bigger gain is that no propellant is needed, so the ship can leave at any time and return without refuelling.

**In space the engine needs far less than 3 N per kW.** At 0.1 N per kW the average Mars trip is still 193 days, because reactor power sets the pace. At 0.01 it is 515 days.

## BSS-VA: aircraft

| | |
|---|---|
| Mass | 40 t |
| Cruise | 230 m/s at 45,000 ft |
| Power | Jet-fuel generators: 7.3 MW in cruise, 20 MW at takeoff |
| Fuel use | about 1,350 kg an hour |
| Runway roll | about 2.3 km |

There is no reactor on board, because a crash could spread radioactive material.

At 70 % efficiency it burns about 14 % **more** fuel than the same aircraft with good electric fans. The gains would be no spinning blades and steering without control surfaces. To save fuel, the engine must exceed 80 %.

## Why there are two vehicles

Reaching orbit takes about 47 MJ of electricity per kilogram of craft. Jet fuel with the oxygen to burn it gives about 4.4 MJ per kilogram, so fuel cannot carry the aircraft to orbit. The reactor could, but it would have to run inside the atmosphere. The two craft share the same engine design instead.

## Backup

The BSS-V engine mount also accepts plasma thrusters. If the new engine falls short, they give 322 N at 5 MW and use 1.5 t of gas a day, so payload would have to give way to gas.

## Checking the assumption

Run the [two-stage bench test](engine-bench-test.md) before building either vehicle. The first stage needs only 1 kW and a scale, and it can detect a twentieth of the push BSS-V needs. The aircraft needs a second set of runs near 0.2 kHz.

| Measured push at 1 kW | What it means |
|---|---|
| 0.0000033 N or less | No more than light could give. Use the plasma thrusters |
| 0.01 N | A major discovery. Good for probes |
| 0.1 N | BSS-V works nearly as designed |
| 3 N | BSS-VA works too |

A different sealed engine, the microwave EmDrive, gave no thrust above the first line when [tested in Dresden](https://d-nb.info/1244138614/34). This engine works differently, but it has to show what that one could not: a push with nothing known to push on.

The numbers come from `model/bss_v.py`, with output in [RESULTS_BSS-V.md](../RESULTS_BSS-V.md).
