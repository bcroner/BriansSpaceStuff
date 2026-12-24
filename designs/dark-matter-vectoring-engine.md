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

### Firing order

The plates stand in a row from front to back. They fire in series, and the wave runs opposite to the direction of travel. The dark matter is thrown with the wave, and the craft gets the equal and opposite push.

| To go | Plates fire | Wave runs |
|---|---|---|
| Forward | 1, 2, 3 ... 12, front to back | Backward |
| Backward, or to brake | 12, 11, 10 ... 1, back to front | Forward |

Each plate fires a sixth of a cycle after the one before, so plates 1 and 7 fire together. At 20 kHz that is 8.3 millionths of a second between plates.

The plates also push on each other, but those pushes cancel inside the craft. Only what the wave throws can move the craft.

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
| Structure and debris shield | 15 t |
| Radiation magnet | None. One would weigh about 38 t, so the crew uses a water shelter inside the payload |
| Payload with crew quarters | 40 t |
| Total | 110 t, within BSS-H's estimated 184 t |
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

## No gas thrusters

BSS-V throws no gas. That is a design rule, so there is no plasma or ion thruster on board and no backup main engine. If the vectoring engine does not work, BSS-V does not fly.

Its coils can do one thing that is already understood. Spread into a large magnetic loop, they catch the stream of charged particles from the Sun, which are smaller than hydrogen atoms and so count as dark matter in the BDECAD model.

| Gas-free push | Best case |
|---|---|
| 100 km2 magnetic bubble, all 5 MW, 110 t ship | 1.7 N, about 1 m/s a day |
| 1,000 km2 bubble, all 5 MW, 110 t ship | 4.6 N, about 4 m/s a day |
| 100 km2 bubble, no power, 500 kg probe | 0.13 N, about 23 m/s a day, away from the Sun |

That is too weak for the crewed ship but promising for a small probe. No one has flown a bubble this large.

## The evidence so far

This engine is not supported by present evidence.

- Known missing matter near Earth is about 40 trillion times too thin for even the smallest push stage 1 can claim. The engine needs some other, far denser matter.
- Planet tracking leaves no room for matter that dense unless it has no ordinary gravity.

The [bench test](engine-bench-test.md) has the figures. Travel times on this page are what the ship would do **if** the engine worked.

## Checking the assumption

Run the [two-stage bench test](engine-bench-test.md) before building either vehicle. The first stage needs only 1 kW and a scale, and it can detect a twentieth of the push BSS-V needs. The aircraft needs a second set of runs near 0.2 kHz.

| Measured push at 1 kW | What it means |
|---|---|
| 0.0000033 N or less | No more than light could give. BSS-V does not fly |
| 0.01 N | A major discovery. Good for probes |
| 0.1 N | BSS-V works nearly as designed |
| 3 N | BSS-VA works too |

A different sealed engine, the microwave EmDrive, gave no thrust above the first line when [tested in Dresden](https://d-nb.info/1244138614/34). This engine works differently, but it has to show what that one could not: a push with nothing known to push on.

The numbers come from `model/bss_v.py`, with output in [RESULTS_BSS-V.md](../RESULTS_BSS-V.md).
