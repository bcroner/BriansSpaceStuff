# BSS-V and BSS-VA: Dark Matter Vectoring Engine craft

![BSS-V and BSS-VA](../drawings/bss-v.png)

> **Assumption:** this design takes the engine as working, with a push of 3 newtons per kilowatt. No test has shown that. Everything below depends on it, and the last section says how to check it.

## The engine

Dark matter here has the meaning used in the BDECAD model: any body smaller than a hydrogen atom. Astronomers use the words for something else.

The engine sends electromagnetic waves through those bodies, throws them one way and is pushed the other. It carries no propellant.

| | |
|---|---|
| Input | Electricity only |
| Emitters | A ring of 12, each separately controlled |
| Steering | Changing the timing between emitters tilts the wave. No moving nozzle |
| Reverse | The wave runs the other way, so the craft brakes without turning round |
| Assumed push at low speed | 3 N per kW |
| Assumed efficiency | 70 % of electrical power becomes motion |

Even a working engine cannot give out more energy than it takes in. Thrust therefore falls as speed rises.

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

Build this before either vehicle:

1. Seal the engine in a closed box, in a vacuum, on a thrust balance.
2. Run it at 1 kW. Light alone could give 3.3 millionths of a newton.
3. Turn it round. The thrust must turn with it.
4. Swap in a dummy load that draws the same power and gives the same heat. The thrust must vanish.
5. Repeat in a second laboratory.

| Measured push at 1 kW | What it means |
|---|---|
| 0.0000033 N or less | No more than light. Use the plasma thrusters |
| 0.01 N | A major discovery. Good for probes |
| 0.1 N | BSS-V works nearly as designed |
| 3 N | BSS-VA works too |

A similar sealed microwave engine, the EmDrive, gave no thrust above the first line when [tested in Dresden](https://d-nb.info/1244138614/34). This engine has to do what that one could not.

The numbers come from `model/bss_v.py`, with output in [RESULTS_BSS-V.md](../RESULTS_BSS-V.md).
